// 中英文切换
{
let zh=true;try{zh=localStorage.getItem('lang')!=='en'}catch{}
const b=document.getElementById('lang'),set=()=>{document.documentElement.lang=zh?'zh-CN':'en';b.textContent=zh?'English':'中文'};
b.addEventListener('click',()=>{zh=!zh;try{localStorage.setItem('lang',zh?'zh':'en')}catch{}set()});set();
}
