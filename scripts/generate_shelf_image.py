#!/usr/bin/env python3
"""Generate a shelf-display image via an OpenAI-compatible /v1/images endpoint.

No key is hard-coded or printed. Key / base URL / model come from the environment:
  SHELF_IMAGE_BASE_URL  (default https://vertex.zyxapi.pp.ua/v1)
  SHELF_IMAGE_API_KEY   (required)
  SHELF_IMAGE_MODEL     (default gpt-image-1)

Text-to-image:  POST {base_url}/v1/images/generations  {"model","prompt","size","n"}
Image-to-image: POST {base_url}/v1/images/edits        multipart, image + prompt
Accepts b64_json and url responses. Stdlib only, no extra dependencies.
"""
import argparse, base64, json, mimetypes, os, sys, urllib.request, urllib.error, uuid

def fail(msg):
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)

def http_json(url, data, headers):
    req = urllib.request.Request(url, data=json.dumps(data).encode(), headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors="ignore")[:500]
        fail(f"HTTP {e.code} from {url}: {body}")

def http_multipart(url, fields, file_path, headers):
    boundary = uuid.uuid4().hex
    body = b""
    for k, v in fields.items():
        body += f"--{boundary}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n".encode()
    fname = os.path.basename(file_path)
    ctype = mimetypes.guess_type(file_path)[0] or "image/jpeg"
    with open(file_path, "rb") as f:
        file_bytes = f.read()
    body += f"--{boundary}\r\nContent-Disposition: form-data; name=\"image\"; filename=\"{fname}\"\r\nContent-Type: {ctype}\r\n\r\n".encode()
    body += file_bytes + f"\r\n--{boundary}--\r\n".encode()
    headers = dict(headers, **{"Content-Type": f"multipart/form-data; boundary={boundary}"})
    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        fail(f"HTTP {e.code} from {url}: {e.read().decode(errors='ignore')[:500]}")

def main():
    p = argparse.ArgumentParser(description="Shelf display image generation (OpenAI-compatible)")
    p.add_argument("--prompt", required=True, help="Image prompt (English preferred, Chinese text quoted verbatim)")
    p.add_argument("--image", help="Reference product photo for image-to-image (/v1/images/edits)")
    p.add_argument("--out", required=True, help="Output PNG path, e.g. generated/shelf-01.png")
    p.add_argument("--model", default=os.environ.get("SHELF_IMAGE_MODEL", "gpt-image-1"))
    p.add_argument("--base-url", default=os.environ.get("SHELF_IMAGE_BASE_URL", "https://vertex.zyxapi.pp.ua/v1"))
    p.add_argument("--size", default="1024x1536")
    p.add_argument("--n", type=int, default=1)
    p.add_argument("--quality", default=None, help="high|medium|low, only if upstream supports it")
    args = p.parse_args()

    key = os.environ.get("SHELF_IMAGE_API_KEY", "").strip()
    if not key:
        fail("SHELF_IMAGE_API_KEY is not set. Export it in your shell / .env, never paste it in chat or code.")
    base = args.base_url.rstrip("/")
    # Accept a base URL with or without a trailing /v1: the script appends
    # /v1/images/... itself, so strip it here (2026-12-01: passing
    # https://chatgpt.zyxapi.pp.ua/v1 built /v1/v1/images/... and got 405).
    if base.endswith("/v1"):
        base = base[:-3]
    headers = {"Authorization": f"Bearer {key}"}

    if args.image:
        if not os.path.isfile(args.image):
            fail(f"reference image not found: {args.image}")
        fields = {"model": args.model, "prompt": args.prompt, "size": args.size, "n": str(args.n)}
        if args.quality:
            fields["quality"] = args.quality
        result = http_multipart(f"{base}/v1/images/edits", fields, args.image, headers)
    else:
        payload = {"model": args.model, "prompt": args.prompt, "size": args.size, "n": args.n}
        if args.quality:
            payload["quality"] = args.quality
        result = http_json(f"{base}/v1/images/generations", payload, dict(headers, **{"Content-Type": "application/json"}))

    data = result.get("data") or []
    if not data:
        fail(f"no image in response: {str(result)[:300]}")
    item = data[0]
    os.makedirs(os.path.dirname(os.path.abspath(args.out)) or ".", exist_ok=True)
    if item.get("b64_json"):
        with open(args.out, "wb") as f:
            f.write(base64.b64decode(item["b64_json"]))
    elif item.get("url"):
        with urllib.request.urlopen(item["url"], timeout=120) as r:
            with open(args.out, "wb") as f:
                f.write(r.read())
    else:
        fail(f"response has neither b64_json nor url: {str(item)[:300]}")
    print(f"saved: {args.out}  model: {args.model}  size: {args.size}")

if __name__ == "__main__":
    main()
