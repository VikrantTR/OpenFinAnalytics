const test=require('node:test'),assert=require('node:assert/strict');const {bank,growth,dcf,volatility}=require('../docs/finance.js');
test('bank ratios',()=>{const a=bank(100,5,95,2,10,200,50);assert.deepEqual(a,[.05,2/95,.05,.2]);});
test('invalid NPA',()=>assert.throws(()=>bank(100,101,95,2,10,200,50)));
test('growth',()=>assert.equal(growth(120,100),.2));
test('DCF',()=>assert.ok(Math.abs(dcf([100],.1,0)-1000)<1e-9));
test('invalid terminal growth',()=>assert.throws(()=>dcf([100],.05,.05)));
test('volatility',()=>assert.equal(volatility([.01,.01],252),0));
test('invalid annualization',()=>assert.throws(()=>volatility([.01,.02],Infinity)));
