"""Metin -> Kokoro fonemleri. Eş yazımlı kelimelerde okunuşu türe ya da cümleye göre düzeltir.
FARK: {kelime: {tür: fonem}}; cümlelerde CUMLE sözlüğü (duzelt.json): {metin: [[kelime, okunuş anahtarı]…]}"""
import re,json,os,functools
B='/home/claude/b2/'
from kokoro_onnx.tokenizer import Tokenizer
_T=Tokenizer()
# ses motorunun Amerikan okunuşu yanlış ya da İngiliz olan kelimeler (CMU sözlüğüyle karşılaştırılarak bulundu)
DEG={'suːpɚstɪʃən':'sˌuːpɚstˈɪʃən','ɪntɚɹʌpt':'ˌɪntɚɹˈʌpt','saʊθiːst':'sˌaʊθˈiːst','nɔːɹθiːst':'nˌɔːɹθˈiːst','mʌltɪplaɪ':'mˈʌltɪplˌaɪ','mʌltɪpəl':'mˈʌltɪpəl','wɛɹæz':'wɛɹˈæz','pɹɪfɜːɹəbəl':'pɹˈɛfɚɹəbəl','koʊɑːpɚɹeɪʃən':'koʊˌɑːpɚɹˈeɪʃən','pɑːɹtɪsɪpeɪʃən':'pɑːɹtˌɪsɪpˈeɪʃən','aɪdɛntɪfɪkeɪʃən':'aɪdˌɛntɪfɪkˈeɪʃən','ɹiːduː':'ɹiːdˈuː','ʌpbɹɪŋɪŋ':'ˈʌpbɹˌɪŋɪŋ','ɹɛkəlɛkt':'ɹˌɛkəlˈɛkt','ɛksplɔɪt':'ɪksplˈɔɪt','ʌndɚɹɛstᵻmət':'ˌʌndɚɹˈɛstᵻmˌeɪt','sɪsɚz':'sˈɪzɚz','bʌfɪt':'bəfˈeɪ','mjʊɹɹæt':'mʊɹˈɑːt','jumʌt':'ˈuːmʊt','juːmʌt':'ˈuːmʊt','dɚjæ':'dˈɛɹjə','njʊɹɹi':'nˈʊɹi','bjuːdi':'bˈuːdi','thændi':'tˈɑːndi','kɛməl':'kəmˈɑːl','ɹᵻsɪstəns':'ɹᵻzˈɪstəns','sɛkɹətɹi':'sˈɛkɹətˌɛɹi','sɛɹᵻməni':'sˈɛɹᵻmˌoʊni','tɛstᵻməni':'tˈɛstᵻmˌoʊni','lɛdʒəndɚɹi':'lˈɛdʒəndˌɛɹi','sɛkəndɚɹi':'sˈɛkəndˌɛɹi','nɛsᵻsɚɹi':'nˈɛsᵻsˌɛɹi','pɹaɪmɚɹi':'pɹˈaɪmˌɛɹi','kæɾɪɡɚɹi':'kˈæɾᵻɡˌɔːɹi','ɐkwɪsɪʃən':'ˌækwᵻzˈɪʃən','feɪlɪɹ':'fˈeɪljɚ','fəmɪlɪɹ':'fəmˈɪljɚ','nuːklɪɹ':'nˈuːkliɚ','ɪntɜːnʃɪp':'ˈɪntɜːnʃˌɪp','dɪstɹɪbjuːt':'dᵻstɹˈɪbjuːt','dɪstɹɪbjuːɾ':'dᵻstɹˈɪbjuːɾ','tɹænsɪʃən':'tɹænzˈɪʃən','spiːsiːz':'spˈiːʃiːz','lɛdʒɪslətɪv':'lˈɛdʒᵻslˌeɪɾɪv','lɛdʒɪslətʃɚ':'lˈɛdʒᵻslˌeɪtʃɚ','aʊtdɔːɹ':'ˈaʊtdɔːɹ','hɛdkwɔːɹɾɚz':'hˈɛdkwɔːɹɾɚz','hjuːmɐnɪtɛɹiən':'hjuːmˌænᵻtˈɛɹiən','vɛdʒɪɾəbəl':'vˈɛdʒtəbəl','hændsʌm':'hˈænsəm','ɹᵻsɔːɹs':'ɹˈiːsɔːɹs'}
_DR=[(re.compile(r'(?:(?<=^)|(?<=[ "]))'+''.join('[ˈˌ]?'+re.escape(c) if c in 'aeiouæɑɔəɛɪʊʌɜɚᵻɐ' else re.escape(c) for c in k)),v) for k,v in DEG.items()]
@functools.lru_cache(None)
def ham(t,dil):
    f=_T.phonemize(t,lang=dil)
    if dil=='en-us':
        for r,v in _DR: f=r.sub(v,f)
    return f
KALIP={'live up to':('lˈaɪv','lˈɪv'),'live up to expectations':('lˈaɪv','lˈɪv'),'use up':('jˈuːs','jˈuːz'),'wind down':('wˈɪnd','wˈaɪnd'),'excuse me':('kjˈuːs','kjˈuːz')}
# okunuş anahtarları (Amerikan)
A={'record.i':'ɹˈɛkɚd','record.f':'ɹᵻkˈɔːɹd','present.i':'pɹˈɛzənt','present.f':'pɹᵻzˈɛnt','object.i':'ˈɑːbdʒɛkt','object.f':'əbdʒˈɛkt','subject.i':'sˈʌbdʒɛkt','subject.f':'səbdʒˈɛkt','project.i':'pɹˈɑːdʒɛkt','project.f':'pɹədʒˈɛkt',
'conduct.i':'kˈɑːndʌkt','conduct.f':'kəndˈʌkt','contract.i':'kˈɑːntɹækt','contract.f':'kəntɹˈækt','contrast.i':'kˈɑːntɹæst','contrast.f':'kəntɹˈæst','conflict.i':'kˈɑːnflɪkt','conflict.f':'kənflˈɪkt','contest.i':'kˈɑːntɛst','content.i':'kˈɑːntɛnt','content.s':'kəntˈɛnt',
'desert.i':'dˈɛzɚt','desert.f':'dᵻzˈɜːt','export.i':'ˈɛkspɔːɹt','export.f':'ɛkspˈɔːɹt','import.i':'ˈɪmpɔːɹt','import.f':'ɪmpˈɔːɹt','increase.i':'ˈɪŋkɹiːs','increase.f':'ɪŋkɹˈiːs','decrease.i':'dˈiːkɹiːs','decrease.f':'dᵻkɹˈiːs','permit.i':'pˈɜːmɪt','permit.f':'pɚmˈɪt',
'produce.f':'pɹədˈuːs','progress.i':'pɹˈɑːɡɹɛs','progress.f':'pɹəɡɹˈɛs','protest.i':'pɹˈoʊtɛst','protest.f':'pɹətˈɛst','rebel.i':'ɹˈɛbəl','refund.i':'ɹˈiːfʌnd','refund.f':'ɹᵻfˈʌnd','reject.f':'ɹᵻdʒˈɛkt','research.i':'ɹˈiːsɜːtʃ','transfer.i':'tɹˈænsfɚ','transfer.f':'tɹænsfˈɜː','transport.i':'tɹˈænspoːɹt','transport.f':'tɹænspˈoːɹt',
'survey.i':'sˈɜːveɪ','upgrade.i':'ˈʌpɡɹeɪd','upgrade.f':'ʌpɡɹˈeɪd','update.i':'ˈʌpdeɪt','update.f':'ʌpdˈeɪt','insult.i':'ˈɪnsʌlt','insult.f':'ɪnsˈʌlt','extract.i':'ˈɛkstɹækt','extract.f':'ɛkstɹˈækt','compound.i':'kˈɑːmpaʊnd','convert.f':'kənvˈɜːt','perfect.s':'pˈɜːfɪkt','separate.s':'sˈɛpɹət','separate.f':'sˈɛpɚɹˌeɪt',
'estimate.i':'ˈɛstɪmət','estimate.f':'ˈɛstɪmˌeɪt','graduate.i':'ɡɹˈædʒuːət','graduate.f':'ɡɹˈædʒuːˌeɪt','associate.f':'əsˈoʊʃɪˌeɪt','associate.i':'əsˈoʊʃɪət','moderate.s':'mˈɑːdɚɹət','appropriate.s':'əpɹˈoʊpɹɪət','use.i':'jˈuːs','use.f':'jˈuːz','close.s':'klˈoʊs','close.f':'klˈoʊz','live.f':'lˈɪv','live.s':'lˈaɪv','lives.i':'lˈaɪvz','lives.f':'lˈɪvz',
'lead.f':'lˈiːd','read.f':'ɹˈiːd','read.g':'ɹˈɛd','tear.i':'tˈɪɹ','tear.f':'tˈɛɹ','tears.i':'tˈɪɹz','wind.i':'wˈɪnd','wind.f':'wˈaɪnd','bow.i':'bˈoʊ','bow.f':'bˈaʊ','row.i':'ɹˈoʊ','house.i':'hˈaʊs','excuse.i':'ɛkskjˈuːs','excuse.f':'ɛkskjˈuːz','abuse.i':'ɐbjˈuːs','refuse.f':'ɹᵻfjˈuːz','minute.i':'mˈɪnɪt','polish.f':'pˈɑːlɪʃ',
'suspect.i':'sˈʌspɛkt','suspect.f':'səspˈɛkt','console.i':'kˈɑːnsoʊl','entrance.i':'ˈɛntɹəns','attribute.f':'ɐtɹˈɪbjuːt','attribute.i':'ˈætɹɪbjuːt','frequent.s':'fɹˈiːkwənt','address.i':'ˈædɹɛs','address.f':'ɐdɹˈɛs','discount.i':'dˈɪskaʊnt','research.f':'ɹᵻsˈɜːtʃ','impact.i':'ˈɪmpækt','impact.f':'ɪmpˈækt','defect.i':'dˈiːfɛkt','alternate.s':'ˈɔːltɚnət','decline.f':'dᵻklˈaɪn','content.f':'kəntˈɛnt',
'uses.i':'jˈuːsᵻz','uses.f':'jˈuːzᵻz','closer.s':'klˈoʊsɚ','closest.s':'klˈoʊsəst','closed.f':'klˈoʊzd','closes.f':'klˈoʊzᵻz','records.i':'ɹˈɛkɚdz','records.f':'ɹᵻkˈɔːɹdz','presents.i':'pɹˈɛzənts','projects.i':'pɹˈɑːdʒɛkts','estimates.i':'ˈɛstɪməts','graduates.i':'ɡɹˈædʒuːəts','graduates.f':'ɡɹˈædʒuːˌeɪts','excuses.i':'ɛkskjˈuːsᵻz','objects.i':'ˈɑːbdʒɛkts','houses.i':'hˈaʊzᵻz','increases.f':'ɪŋkɹˈiːsᵻz','increased.f':'ɪŋkɹˈiːst','contracts.i':'kˈɑːntɹækts','living.f':'lˈɪvɪŋ','leads.f':'lˈiːdz'}
KEL=sorted({k.split('.')[0] for k in A})
DUZ=json.load(open(B+'arac/duzelt.json')) if os.path.exists(B+'arac/duzelt.json') else {}
def misaki(f,dil):
    """espeak yazımını Kokoro'nun eğitildiği fonem yazımına çevirir (yoksa boy → "bay", lawyer → "liar" gibi duyuluyor)"""
    for a,b in (('ɚɹ','ɚ'),('aɪ','I'),('aʊ','W'),('dʒ','ʤ'),('eɪ','A'),('tʃ','ʧ'),('ɔɪ','Y'),('əl','ᵊl'),('ɐ','ə')): f=f.replace(a,b)
    if dil=='en-us':
        for a,b in (('oʊ','O'),('ɚ','əɹ'),('ɜːɹ','ɜɹ'),('ɜː','ɜɹ'),('ɪə','iə'),('ː',''),('ɾ','T'),('o','ɔ'),('ɹɹ','ɹ')): f=f.replace(a,b)
    else:
        for a,b in (('eə','ɛː'),('iə','ɪə'),('əʊ','Q'),('ɚ','ə')): f=f.replace(a,b)
    return f
_K=r'(?<![^\s"“(—])'
def incele(f,tek):
    """espeak'in birleştirdiği küçük sözcükleri ayırır; I ve a, Kokoro'nun eğitildiği vurguyla yazılır (yoksa cümle başındaki "I" duyulmuyor)"""
    f=f.replace('ʔn̩','tᵊn').replace('ʔn','tᵊn')
    if tek: return re.sub('ʤ$','dʒ',f)+('' if f[-1:] in '.!?' else '.')
    f=re.sub(_K+r'(ɪn|ʌv|ɔn|fɹʌm|wɪð|ðæt|wʌz)(ðə|ðɪ|ði|ə)(?=\s)',r'\1 \2',f); f=re.sub(_K+r'I(ˈæm|ˈam|əm)(?=[\s,.!?;:]|$)',lambda m:'ˌI '+(m[1] if 'ˈ' in m[1] else 'ɐm'),f)
    f=re.sub(_K+r"I(?=(m|d|v|l|ᵊl)?(?:[\s,.!?;:—…]|$))",'ˌI',f); return re.sub(_K+r'ə(n?)(?=\s)',r'ɐ\1',f)
# Türkçe ve başka adlar: ses motorunun doğru okuduğu yazım
SOY={'Ece':'Ejjay','Efe':'Effay','Cem':'Jem','Naciye':'Nahjiya','Otieno':'Ottyenno','Beridze':'Beridzuh','Zanele':'Zanellay'}
_SR=re.compile(r'\b('+'|'.join(SOY)+r')\b')
def bagR(t,f):
    """“Mina writes” → motor araya r ekliyor (Miner writes); a ile biten kelimede bu r silinir"""
    if not re.search(r'[a-z]a (r|wr)',t): return f
    K=[m[1] for m in re.finditer(r"\b([A-Za-z']*(?:er|or|ar|ure|re|a)) (?=r|wr)",t)]; i=0
    def d(m):
        nonlocal i; w=K[i] if i<len(K) else ''; i+=1; return 'ə ɹ' if w.endswith('a') else m[0]
    return re.sub('ɚ ɹ',d,re.sub('ɚ ([ˈˌ]?)ɹ',lambda m:'ɚ ɹ' if not m[1] else m[0],f))
KTEK={'into':'ˈɪntʊ','any':'ˈɛni'}
def kfonem(t,tip='',tek=0,dil='en-us'): return incele(misaki(fonem(t,tip,tek,dil),dil),tek)
def fonem(t,tip='',tek=0,dil='en-us'):
    f=ham(_SR.sub(lambda m:SOY[m[1]],t).replace(' / ','. '),dil)
    if not tek: f=bagR(t,f)
    if tek and t.lower() in KALIP: a,b=KALIP[t.lower()]; return f.replace(a,b)
    if tek and t.lower() in KTEK: return KTEK[t.lower()]
    if tek:
        y={'f':'f','i':'i','s':'s'}.get(tip); k=f'{t.lower()}.{y}'
        return A[k] if k in A else f
    if re.search(r'\bexcuse me\b',t,re.I): f=re.sub(r'(kskj[ˈˌ]?uː)s( m)',r'\1z\2',f)
    for kel,ad,sira in DUZ.get(t,[]):
        D=[A[k] for k in A if k.split('.')[0]==kel]+EKS.get(kel,[]); R='|'.join(sorted({''.join('[ˈˌ]?'+re.escape(c) if c in 'aeiouæɑɔəɛɪʊʌɜɚᵻɐ' else re.escape(c) for c in re.sub('[ˈˌ]','',d)) for d in D},key=len,reverse=True))
        M=[m for m in re.finditer(r'(?:(?<=^)|(?<=[ "]))(?:'+R+r')(?=[ .,!?;:"]|$)',f)]
        if len(M)>sira: m=M[sira]; f=f[:m.start()]+A[ad]+f[m.end():]
        else: print('DÜZELTİLEMEDİ',t,kel,f)
    return f
EKS={'record':['ɹɛkɔːɹd','ɹɪkɔːɹd'],'present':['pɹᵻzɛnt','pɹɪzɛnt'],'use':['juːz','juːs'],'perfect':['pɜːfɛkt','pɚfɛkt'],'project':['pɹədʒɛkt'],'refund':['ɹiːfʌnd','ɹɪfʌnd'],'excuse':['ɛkskjuːs','ɛkskjuːz'],'estimate':['ɛstᵻmeɪt','ɛstᵻmət','ɛstɪmeɪt'],'graduate':['ɡɹædjuːeɪt','ɡɹædʒuːeɪt','ɡɹædjuːət','ɡɹædʒuːət'],'separate':['sɛpɹət','sɛpɚɹət','sɛpɚɹeɪt','sɛpɹeɪt'],'transfer':['tɹænsfɜːɹ','tɹænsfɜː'],'row':['ɹoʊ','ɹaʊ'],'tear':['tɪɹ','tɛɹ'],'object':['ɑːbdʒɛkt','əbdʒɛkt'],'increase':['ɪŋkɹiːs'],'decrease':['diːkɹiːs','dᵻkɹiːs'],'research':['ɹᵻsɜːtʃ','ɹiːsɜːtʃ'],'protest':['pɹoʊtɛst','pɹətɛst'],'attribute':['ætɹɪbjuːt'],'appropriate':['əpɹoʊpɹɪət','əpɹoʊpɹɪeɪt'],'closest':['kloʊsɪst','kloʊzɪst'],'closer':['kloʊsɚ','kloʊzɚ']}
