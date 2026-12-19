const {open,launch,shot,source}=require('./look.cjs');(async()=>{const b=await launch();try{
for(const [w,h,mode='default']of [[390,844],[1440,960],[320,720],[768,1024],[390,844,'scale'],[320,720,'scale'],[1440,960,'scale'],[320,720,'spacing'],[844,390]]){
 const p=await open(b,w,h),save=async n=>shot(p,`${mode}-${w}-${n}`);if(mode!=='default')await p.addStyleTag({content:mode==='scale'?'html{font-size:200%!important}':'*:not(svg *){line-height:1.5!important;letter-spacing:.12em!important;word-spacing:.16em!important}p{margin-bottom:2em!important}'});
 await p.evaluate(()=>setLanguage('en'));await save('home');await p.evaluate(()=>goTopic('storage'));await save('lesson');await p.evaluate(()=>{$('[data-a=parts]').click();choosePin(2)});await save('parts');await p.evaluate(()=>{$('[data-a=quiz]').click();qIndex=4;answers=[0,0,0,1];render()});await save('two');await p.evaluate(()=>{pickAnswer(0);nextQuestion()});await save('result');
 await p.evaluate(()=>{goTopic('board');$('[data-a=quiz]').click();qIndex=4;render();pickAnswer(0)});await save('board');
 if(w>=768||w===390){await p.evaluate(()=>{state.content.board.submission=cp(state.content.board.live);state.area='review';render()});await save('review')}
 await p.context().close();
}}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1})
