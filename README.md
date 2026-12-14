# 表面粗さNAVI

設計者向けに、図面に指定する表面粗さ（Ra）を決めるための早見サイト。

- 3つの質問・用途一覧から推奨 Ra を表示
- 粗さのものさし、換算表
- 図面への記載方法（JIS B 0031）

`index.html` 1ファイルで動作します。

© 2026 Kazuki Suzawa

## 公開

<https://vizmock.com/arasa/> で公開しています（Cloudflare Workers、Worker「arasa」）。`main` にプッシュすると、Cloudflare が `build.sh` を動かして自動で公開します。

- `build.sh` は、`index.html` に題名・canonical・OGP・構造化データを足した写しを `dist/arasa/index.html` に置きます（`tools/add-arasa.js`）。`index.html` そのものは変えません。
- `vizmock.com/arasa*` だけがこの Worker に届きます（ダッシュボードで設定したルート）。ほかの URL は入り口の Worker「vizmock」（`ion000/vizmock`）が答えます。
- `404.html` は、`ion000/vizmock` の `public/404.html` の写しです。
- `og.jpg` は SNS で共有したときの画像（1200×630）です。`python3 tools/gen-og.py` で作ります（Chrome のヘッドレスと macOS の sips を使います）。題名や説明を変えたら作り直します。
