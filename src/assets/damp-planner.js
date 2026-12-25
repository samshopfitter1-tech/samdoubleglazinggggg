/* Damp report planner on /awaabs-law-letting-agents/. Runs in the page only: nothing is stored or sent.
   Dates follow the social housing time limits (GOV.UK, checked 25 Dec 2026). Bank holidays: England and Wales, from gov.uk/bank-holidays. */
(function(){
'use strict';
var f=document.getElementById('dp-form'),out=document.getElementById('dp-out'),err=document.getElementById('dp-err');if(!f)return;
var WA='447399331633';
var BH='2026-01-01 2026-04-03 2026-04-06 2026-05-04 2026-05-25 2026-08-31 2026-12-25 2026-12-28 2027-01-01 2027-03-26 2027-03-29 2027-05-03 2027-05-31 2027-08-30 2027-12-27 2027-12-28 2028-01-03 2028-04-14 2028-04-17 2028-05-01 2028-05-29 2028-08-28 2028-12-25 2028-12-26 2029-01-01 2029-03-30 2029-04-02 2029-05-07 2029-05-28 2029-08-27 2029-12-25 2029-12-26'.split(' ');
var ADVICE={
 inside:['us','Water on the room side','This is usually damp air settling on cold glass. We can check the seals, the hinges and whether the window can take a trickle vent. Ask for the extractor fans and heating to be checked too.'],
 between:['us','Mist between the panes','The sealed glass unit has failed. We replace the glass and keep the frame.'],
 mould:['us','Black mould by the window','Cleaning it is not enough if the cause is still there. We check for worn seals, gaps and missing vents. If the wall around the window is wet too, it may need another trade.'],
 stuck:['us','Window won\'t open, close or lock','Usually a hinge, handle or lock repair. Until it is fixed the tenant can\'t air the room properly or keep the heat in.'],
 draught:['us','Draught or rain getting in','We check the rubber seals, how the window closes and the sealant around the frame.'],
 broken:['us','Broken or cracked glass','We can board it up the same day, and usually fit standard glass the next day. Toughened glass takes 3 to 4 days.'],
 wall:['other','Damp patch or leak','This is not usually a window job. Ask a plumber, a roofer or a damp surveyor to find where the water is coming from.']};
function pad(n){return(n<10?'0':'')+n}
function iso(d){return d.getUTCFullYear()+'-'+pad(d.getUTCMonth()+1)+'-'+pad(d.getUTCDate())}
function parse(s){var m=/^(\d{4})-(\d\d)-(\d\d)$/.exec(s||'');if(!m)return null;var d=new Date(Date.UTC(+m[1],m[2]-1,+m[3]));return iso(d)===s?d:null}
function addDays(d,n){return new Date(d.getTime()+n*864e5)}
function working(d){var w=d.getUTCDay();return w!==0&&w!==6&&BH.indexOf(iso(d))<0}
function addWorking(d,n){while(n>0){d=addDays(d,1);if(working(d))n--}return d}   /* counting starts the day after */
function plan(d){var i=addWorking(d,10);return{investigate:i,summary:addWorking(i,3),safe:addWorking(i,5),prevent:addDays(i,84)}}
function nice(d){return d.toLocaleDateString('en-GB',{weekday:'short',day:'numeric',month:'short',year:'numeric',timeZone:'UTC'})}
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
function fail(m,focus){err.textContent=m;err.hidden=false;if(focus)focus.focus()}
var now=new Date(),di=f.elements.date;di.value=now.getFullYear()+'-'+pad(now.getMonth()+1)+'-'+pad(now.getDate());
f.addEventListener('submit',function(e){
 e.preventDefault();err.hidden=true;
 var picked=[].slice.call(f.querySelectorAll('[name=sign]:checked')).map(function(x){return x.value});
 if(!picked.length)return fail('Tick at least one thing the tenant reported.',f.querySelector('[name=sign]'));
 var d=parse(di.value);if(!d||iso(d)<di.min||iso(d)>di.max)return fail('Check the date you were told.',di);
 var urgent=f.elements.risk.value==='yes',pc=f.elements.postcode.value.trim().toUpperCase(),p=plan(d);
 var us=picked.filter(function(k){return ADVICE[k][0]==='us'}),other=picked.filter(function(k){return ADVICE[k][0]==='other'});
 out.textContent='';
 if(urgent)out.appendChild(el('p','dp-urgent','Treat this as an emergency. Social landlords must investigate and make it safe within 24 hours. If anyone is in immediate danger, call 999.'));
 function group(title,keys,cls){if(!keys.length)return;out.appendChild(el('h3','',title));var u=el('ul');keys.forEach(function(k){var li=el('li',cls);li.appendChild(el('b','',ADVICE[k][1]));li.appendChild(el('span','',ADVICE[k][2]));u.appendChild(li)});out.appendChild(u)}
 group('We can help with',us,'');group('Call someone else for',other,'other');
 out.appendChild(el('h3','','Dates to aim for'));
 var rows=[];if(urgent)rows.push(['Make the emergency safe','Within 24 hours of being told']);
 rows.push(['Finish the investigation',nice(p.investigate)],['Send the tenant a written summary',nice(p.summary)],['Make it safe',nice(p.safe)],['Start longer-term work, at the latest',nice(p.prevent)]);
 var t=el('table','dp-dates'),b=el('tbody');rows.forEach(function(r){var tr=el('tr'),th=el('th','',r[0]);th.scope='row';tr.appendChild(th);tr.appendChild(el('td','',r[1]));b.appendChild(tr)});t.appendChild(b);out.appendChild(t);
 out.appendChild(el('p','sofa-small','These follow the time limits for social housing and are a planning guide, not a legal deadline for private lets. The last three dates count from the last day for the investigation, so they come sooner if you finish sooner.'));
 var msg=['Hi Sam, I have a damp report on a rental property.','Postcode: '+(pc||'____'),'Reported on: '+nice(d)].concat(urgent?['URGENT: someone may be at risk']:[]).concat(['Tenant reports:']).concat(picked.map(function(k){return'- '+ADVICE[k][1]})).concat(['We want to finish checking by: '+(urgent?'within 24 hours':nice(p.investigate)),"I'll attach photos of the windows."]).join('\n');
 var act=el('div','dp-act');
 if(us.length){var a=el('a','btn btn-wa','Send this to us on WhatsApp');a.href='https://wa.me/'+WA+'?text='+encodeURIComponent(msg);a.target='_blank';a.rel='noopener';act.appendChild(a)}
 var c=el('button','btn btn-outline','Copy the plan');c.type='button';
 var text=['Damp report plan'+(pc?' for '+pc:''),'Reported on: '+nice(d),'','Reported:'].concat(picked.map(function(k){return'- '+ADVICE[k][1]+': '+ADVICE[k][2]})).concat(['','Dates to aim for (planning guide, based on social housing time limits):']).concat(rows.map(function(r){return'- '+r[0]+': '+r[1]})).join('\n');
 c.onclick=function(){var ok=function(){c.textContent='Copied'},no=function(){c.textContent='Copy did not work'};if(navigator.clipboard)navigator.clipboard.writeText(text).then(ok,no);else no()};
 act.appendChild(c);out.appendChild(act);
 if(window.matchMedia('(max-width:900px)').matches)out.scrollIntoView({block:'start'});out.focus({preventScroll:true});
});
window.sdgDampPlan=function(s){var p=plan(parse(s)),r={};for(var k in p)r[k]=iso(p[k]);return r};
})();
