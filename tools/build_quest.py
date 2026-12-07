import sys
src, out = sys.argv[1], sys.argv[2]
S = open(src).read()
boot = """  /* Quest 확인용 배포본: 같은 폴더의 project.json이 있으면 불러오고 바로 XR 미리보기로 연다 */
  (async function questBoot() {
    try { localStorage.removeItem('vrcomics.project.v1'); } catch (err) { }   // 퀘스트 페이지는 늘 최신 데모(또는 project.json)로 시작
    await saveInit();
    try {
      const r = await fetch('project.json', { cache: 'no-store' });
      if (r.ok) { const d = await r.json(); await openSaved(d, m => dataUrlToBlob(m.data), '배포된 프로젝트를'); histReset(); sv.dirty = false; saveUi(); }
    } catch (err) { }
    setPanel('lp', false); setRp(false);
    if (typeof pvFull === 'function') pvFull(true); else setMode('preview');
  })();
"""
assert S.count("\n  saveInit();\n") == 1
S = S.replace("\n  saveInit();\n", "\n" + boot)
open(out, 'w').write(S)
