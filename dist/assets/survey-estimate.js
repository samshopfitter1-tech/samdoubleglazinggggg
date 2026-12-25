/* Survey report price guide on /survey-report-window-repairs/. Runs in the page only: nothing is stored or sent.
   Prices come from data-lo / data-hi on each tick box (set in build.py, same as the repair price list). */
(function(){
'use strict';
var f=document.getElementById('sv-form'),out=document.getElementById('sv-out'),err=document.getElementById('sv-err');if(!f)return;
var WA='447399331633',shown=false;
var boxes=[].slice.call(f.querySelectorAll('[name=item]'));
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
function gbp(n){return'£'+n.toLocaleString('en-GB')}
function range(lo,hi){return hi===null?'From '+gbp(lo):gbp(lo)+' to '+gbp(hi)}
function qty(b){return +f.elements['qty-'+b.value].value||1}
function calc(){
 var r={lines:[],lo:0,hi:0,open:false,priced:0,photo:0};
 boxes.forEach(function(b){if(!b.checked)return;var n=qty(b),lo=b.dataset.lo,hi=b.dataset.hi,l={name:b.dataset.label,n:n,price:'Priced from photos'};
  if(lo===''){r.photo++}else{r.priced++;r.lo+=lo*n;if(hi===''){r.open=true;r.hi+=lo*n}else r.hi+=hi*n;l.price=range(lo*n,hi===''?null:hi*n)}
  r.lines.push(l)});
 r.total=r.priced?range(r.lo,r.open?null:r.hi):'';return r}
function render(){
 var r=calc();out.textContent='';
 if(!r.lines.length){out.appendChild(el('p','dp-empty','Tick at least one problem to see a guide price.'));return}
 var pc=f.elements.postcode.value.trim().toUpperCase(),who=f.elements.who.value;
 if(r.priced){out.appendChild(el('p','sv-k','Guide price, supplied and fitted'));out.appendChild(el('p','sv-total',r.total));
  if(r.photo)out.appendChild(el('p','sv-plus','Plus '+(r.photo===1?'one repair':r.photo+' repairs')+' we price from photos'))}
 else{out.appendChild(el('p','sv-k','Guide price'));out.appendChild(el('p','sv-total','We need photos'));out.appendChild(el('p','sv-plus','The price depends on the cause, so we work it out from your photos.'))}
 var t=el('table','dp-dates'),b=el('tbody');r.lines.forEach(function(l){var tr=el('tr'),th=el('th','',l.name+(l.n>1?' × '+l.n:''));th.scope='row';tr.appendChild(th);tr.appendChild(el('td','',l.price));b.appendChild(tr)});t.appendChild(b);out.appendChild(t);
 out.appendChild(el('p','sofa-small','This is a guide, not a quote. Size, type of glass, access and location change the price. You get a written quote after we have seen clear photos or visited.'));
 var msg=['Hi Sam, a home survey report has flagged the windows or doors.',who+'.','Property postcode: '+(pc||'____'),'','The report mentions:'].concat(r.lines.map(function(l){return'- '+l.name+' × '+l.n})).concat(r.priced?['','Guide price on your website: '+r.total]:[]).concat(['','I need the quote by: ____',"I'll attach the page from the report and any photos."]).join('\n');
 var act=el('div','dp-act'),a=el('a','btn btn-wa','Get a written quote on WhatsApp');a.href='https://wa.me/'+WA+'?text='+encodeURIComponent(msg);a.target='_blank';a.rel='noopener';act.appendChild(a);out.appendChild(act);
 out.appendChild(el('p','sofa-small','WhatsApp opens with this list filled in. Add your photos there, then press send.'));
}
boxes.forEach(function(b){var q=f.elements['qty-'+b.value].closest('.sv-qty');q.hidden=!b.checked;b.addEventListener('change',function(){q.hidden=!b.checked;err.hidden=true})});
f.addEventListener('change',function(){if(shown)render()});
f.elements.postcode.addEventListener('input',function(){if(shown)render()});
f.addEventListener('submit',function(e){
 e.preventDefault();err.hidden=true;
 if(!calc().lines.length){err.textContent='Tick at least one problem from the report.';err.hidden=false;boxes[0].focus();return}
 if(!shown&&window.sdgTrack)window.sdgTrack('survey_estimate',{});
 shown=true;render();
 if(window.matchMedia('(max-width:900px)').matches)out.scrollIntoView({block:'start'});out.focus({preventScroll:true});
});
window.sdgSurveyEstimate=calc;
})();
