// Only original, published curriculum fields qualify. Locked reviews, drafts,
// historical questions, user names, custom lessons and gallery order are separate.
const previousCopy='__LEGACY_DELTA__';
let previousFields;
function refreshCurriculum(state){
 if(!state?.content || state.v!==1 || state.atlasRevision>=2)return state;
 previousFields??=JSON.parse(atob(previousCopy));
 for(const [k,changes] of Object.entries(previousFields)){
  const entry=state.content[k];
  if(!entry?.live || entry.published===false)continue;
  const lesson=normalizeLesson(entry.live);
  for(const [path,previous] of changes){
   const parts=path.split('.'),field=parts.pop();
   let saved=lesson,updated=topics[k];
   for(const step of parts){saved=saved?.[step];updated=updated?.[step]}
   if(saved?.[field]===previous && typeof updated?.[field]==='string')saved[field]=updated[field];
  }
  entry.live=lesson;
 }
 return state;
}
