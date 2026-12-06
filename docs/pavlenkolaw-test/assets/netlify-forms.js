/* Independent callback handling. Enable Netlify form detection before testing. */
(function(){
function prepare(){document.querySelectorAll('form[id^="form"]').forEach(form=>{form.action='/';form.method='POST';form.dataset.netlifyCallback='true';form.setAttribute('name','callback');});}
new MutationObserver(prepare).observe(document.documentElement,{childList:true,subtree:true});
prepare();
// Capture before the old Tilda submit listeners, including forms generated later.
window.addEventListener('submit',async event=>{
const form=event.target;if(!form.matches('form[data-netlify-callback]'))return;
event.preventDefault();event.stopImmediatePropagation();
const tel=form.querySelector('input[type="tel"]');const value=tel?tel.value.trim():'';
if(value.replace(/\D/g,'').length<10){if(tel){tel.setCustomValidity('Введите номер телефона');tel.reportValidity();tel.addEventListener('input',()=>tel.setCustomValidity(''),{once:true});}return;}
if(form.dataset.sending==='true')return;form.dataset.sending='true';
const button=form.querySelector('button[type="submit"],input[type="submit"]');if(button)button.disabled=true;
let status=form.querySelector('[data-callback-status]');if(!status){status=document.createElement('div');status.dataset.callbackStatus='';status.setAttribute('role','status');status.style.cssText='padding:12px 0;font:16px/1.5 sans-serif;';form.appendChild(status);}
try{const phone=(form.querySelector('input[name="Phone"]')?.value||value).trim();const data=new URLSearchParams({'form-name':'callback',phone,page:location.pathname,website:''});
const response=await fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:data.toString()});
if(!response.ok)throw new Error('submission failed');status.textContent='Спасибо! Мы свяжемся с вами.';form.reset();
}catch(error){status.textContent='Не удалось отправить заявку. Позвоните нам: +7 (473) 333 54 15.';}
finally{delete form.dataset.sending;if(button)button.disabled=false;}
},true);
})();
