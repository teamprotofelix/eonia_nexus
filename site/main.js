const find = s => document.querySelector(s)
const slides = [
  ['horizon','HUMAN × AI','EONIA NEXUS',find('#intro').innerText,'프로젝트 탐색','#worlds'],
  ['prism','CREATIVE LAB','NOEMA','하나의 감각에서 시작한 38개의 세계.\n빛과 색으로 그린 상상 속을 걸어 보세요.','창작 실험실로','https://creative-lab.moip.ai.kr/'],
  ['astra','THE LIVING WORLD','ASTRA','세계수의 가지마다 새로운 이야기가 자랍니다.\n아스트라호의 다음 기항지를 찾아보세요.','아스트라로','https://astra.moip.ai.kr/'],
  ['book','OPEN CODE INTELLIGENCE','LOGOS-01','기계가 지식을 연결하는 방식을\n코드 한 줄씩 따라가 봅니다.','코드 살펴보기','https://github.com/teamprotofelix/Logos_Symbolic_AI']
]
let current=0
function advance(step) {
  current=(current+step+slides.length)%slides.length
  const [image,tag,title,description,label,url]=slides[current]
  find('#scene').src='art/'+image+'.webp'
  find('#tag').textContent=tag
  find('h1').textContent=title
  find('#intro').innerText=description
  find('.primary').href=url
  find('.primary').firstChild.nodeValue=label+' '
  find('.primary span').textContent=current?'↗':'↓'
  find('.controls b').textContent='0'+(current+1)
  find('.controls i').style.setProperty('--pct',(current+1)*25+'%')
}
document.querySelectorAll('button').forEach((button,i)=>button.onclick=()=>advance(i?1:-1))

// Perspective projection of a star volume. The camera follows pointer movement.
const canvas=find('canvas'), ctx=canvas.getContext('2d')
const stars=Array.from({length:550},()=>[Math.random()*2-1, Math.random()*2-1, .28+Math.random()*1.5])
let x=0,y=0,frame
function draw(){
  const w=canvas.width,h=canvas.height
  ctx.clearRect(0,0,w,h)
  ctx.fillStyle='#fffaff'
  for(const [u,v,z] of stars){
    ctx.globalAlpha=Math.min(.84,.44/z)
    ctx.beginPath()
    ctx.arc(w/2+(u*w*.75-x)/z,h/2+(v*h*.75-y)/z,1/z,0,Math.PI*2)
    ctx.fill()
  }
}
function resize(){
  canvas.width=canvas.clientWidth*2
  canvas.height=canvas.clientHeight*2
  draw()
}
resize()
addEventListener('resize',resize)
find('.hero').onpointermove=e=>{
  if(matchMedia('(prefers-reduced-motion: reduce)').matches)return
  x=(e.clientX/innerWidth-.5)*45
  y=(e.clientY/innerHeight-.5)*35
  cancelAnimationFrame(frame)
  frame=requestAnimationFrame(draw)
}
