# shelf-display-image

货架陈列生图 skill，给本地 agent 用。改编自 Imiva `imiva-shelf-display-image`（MIT），
已去掉 IMIVA / IMIVA MCP，改走用户自己的 OpenAI 兼容生图 key。

## 装到本地 agent

Claude Code：

```bash
cp -r shelf-display-image ~/.claude/skills/shelf-display-image
```

Codex / Cursor / Gemini CLI：按各自的 skills 目录放一份，同名即可。

## 配置

```bash
export SHELF_IMAGE_BASE_URL="https://vertex.zyxapi.pp.ua/v1"  # 或上游直连地址
export SHELF_IMAGE_API_KEY="你的生图 key"                      # 只放环境变量 / 本地 .env
export SHELF_IMAGE_MODEL="gpt-image-1"                         # 必须是该 endpoint /v1/models 里有的名字
```

先验模型：`curl -H "Authorization: Bearer $SHELF_IMAGE_API_KEY" $SHELF_IMAGE_BASE_URL/models`

注意：2026-11-27 实测，new-api 网关 `vertex-main` 令牌只列出 4 个 Gemini 文本模型，
还没有生图模型。走网关要先在 new-api 上加一个生图渠道（type 1，GPT-Image 上游），
或者直接把 `SHELF_IMAGE_BASE_URL` 指向上游。

## 用法

```bash
# 文生图
python3 scripts/generate_shelf_image.py \
  --prompt "Supermarket hanging-strip display, ..." \
  --size 1024x1536 --out generated/shelf-01.png

# 图生图（有产品图时优先，包装保真）
python3 scripts/generate_shelf_image.py \
  --prompt "Place this exact product, packaging and logo unchanged, into a ..." \
  --image /path/to/product.jpg \
  --size 1024x1536 --out generated/shelf-01.png
```

提示词模板见 `references/prompt-template.md`，默认 `hanging-strip` 就是用户那张
黄色挂条 + PDQ 展示盒 + 价签的款式。
