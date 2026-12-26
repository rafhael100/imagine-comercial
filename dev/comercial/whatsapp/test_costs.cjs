const assert = require('node:assert/strict');
const data = require('./catalog.json');
const {calculate,brl} = require('./whatsapp.js');
const quote=(id,inputs={})=>calculate(data,id,inputs);
const basic='essencial', mid='profissional', top='escala';
const cases = [
  [basic,{},499,1289], [mid,{},999,1789], [top,{},1490,2280],
  [basic,{api:1},989,1779], [basic,{api:2},1479,2269],
  [mid,{voice:true},1589,2379], [mid,{voice:true,api:1},2079,2869],
  [basic,{number:1,calls:2},1169,1959], [basic,{calls:100},689,1479],
  [mid,{voice:true,setupVoice:true},1589,2379], [top,{transcript:true},1579,2369],
  [mid,{agent:true,custom:true},999,1789], [basic,{api:-2,number:'',calls:NaN},499,1289],
  [top,{number:1,calls:3,api:2,transcript:true,voice:true},3819,4609]
];
for (const [plan,input,monthly,first] of cases) {
  const q=quote(plan,input);
  assert.deepEqual([q.recurring,q.first],[monthly*100,first*100],JSON.stringify([plan,input]));
}
assert.equal(quote(mid,{voice:true,setupVoice:true}).scenario,286900);
assert.equal(quote(mid,{setupVoice:true}).proposed,0);
assert.equal(quote(basic,{number:2,setupNumber:true,api:2,setupApi:true}).proposed,96000);
assert.equal(quote(mid,{agent:true}).external.length,1);
assert(quote(mid,{custom:true}).pending[0].includes('sob consulta'));
assert.equal(quote(mid,{api:2,number:2}).plan.people,2000);
console.log('OK',cases.length,'composições e 6 regras de separação de valores');

assert.equal(brl(178900).replace(/\s/g,' '),'R$ 1.789');
assert.equal(brl(79000).replace(/\s/g,' '),'R$ 790');
