set -eu
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -r site "$tmp/"
sed -i 's/loading="lazy"//g; /<\/body>/i <script defer src="check.js"></script>' "$tmp/site/index.html"
cat > "$tmp/site/check.js" <<'JS'
onload = async () => {
  await Promise.all([...document.images].map(img=>img.decode()))
  const buttons=document.querySelectorAll('button')
  for (const j of [1,1,1,1,0,1]) {
    buttons[j].click()
    await document.querySelector('#scene').decode()
    if(document.body.scrollWidth>document.documentElement.clientWidth) throw Error('overflow')
  }
  if(document.querySelector('h1').innerText==='EONIA NEXUS' && document.querySelector('.primary').hash==='#worlds' && document.querySelector('canvas').width===document.documentElement.clientWidth*2 && document.querySelectorAll('.grid a[href^="https://"]').length===4)
    document.body.dataset.result='passed'
}
JS
for width in 320 390 1440; do
  google-chrome --headless --no-sandbox --disable-gpu --window-size="$width,900" --virtual-time-budget=5000 --dump-dom "file://$tmp/site/index.html" > "$tmp/result"
  grep -q 'data-result="passed"' "$tmp/result"
  echo "Passed $width"
done
