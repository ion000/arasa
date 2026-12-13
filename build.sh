#!/bin/sh
# Cloudflare（Worker「arasa」）で公開するファイルを dist に並べる。
#   dist/arasa/index.html ← index.html に、題名・canonical・OGP などと下のリンクを足した写し（tools/add-arasa.js）
#   dist/404.html         ← vizmock.com/arasa/ の下で見つからない URL の 404（vizmock の 404.html の写し）
# vizmock.com/arasa* だけがこの Worker に届く（ルート）。ほかの URL は入り口の Worker「vizmock」が答える。
set -e
rm -rf dist
mkdir -p dist/arasa
node tools/add-arasa.js index.html dist/arasa/index.html
cp 404.html dist/404.html
