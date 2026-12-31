import streamlit as st
from unit_01 import UNIT
from unit_02 import LESSONS, GRAMMAR, UNIT_2_TITLE
from grammar import show_grammar
from exams import show_exam
from paragraph import show_paragraph
from ai_corrector import show_corrector
from subscriptions import sidebar
st.set_page_config(page_title="منصة الأستاذة اعتماد السيد أحمد متولي",page_icon="🇬🇧",layout="wide")
st.markdown("<style>.stApp{background:#f5faff;color:#182c47}h1,h2,h3,p,label{color:#182c47!important}</style>",unsafe_allow_html=True)
st.title("🇬🇧 منصة الأستاذة اعتماد السيد أحمد متولي")
st.caption("الصف الرابع الابتدائي | إنجليزي | الترم الأول 2026/2027")
st.info("📞 الاشتراك والمحفظة: 01227125491 | نسخة تعليمية قيد الإعداد")
sidebar()
tabs=st.tabs(['📚 الوحدات','📘 الجرامر','📝 الاختبارات','✍️ البراجراف','📸 المصحح الذكي'])
with tabs[0]:
 unit=st.selectbox('اختاري الوحدة',['Unit 1: The Five Senses','Unit 2: My Community'])
 if unit.startswith('Unit 1'):
  st.header(UNIT['title'])
  st.info('الدرس الأول من الوحدة الأولى؛ بقية دروسها قيد الإعداد.')
  for word in UNIT['words']:st.markdown(f"**{word['en']}** : {word['ar']}")
  for i,q in enumerate(UNIT['questions']):
   st.write(q['q'])
   a=st.radio('اختاري',q['options'],index=None,key=f'u1_{i}')
   if st.button('صححي',key=f'c1_{i}'):
    if a is None:st.warning('اختاري إجابة')
    elif a==q['answer']:st.success('🎈 ممتاز!')
    else:st.error('💥 حاولي تاني');st.info(f"{q['answer']} | {q['note']}")
 else:
  st.header(UNIT_2_TITLE)
  st.caption('محتوى مبني على الصور المتاحة؛ أسئلة أصلية إضافية. ليست مراجعة كاملة لكل صفحات الكتاب.')
  titles=[x['title'] for x in LESSONS]
  chosen=st.selectbox('الدرس',titles)
  lesson=LESSONS[titles.index(chosen)]
  tw,tr,tg,tq,twrite=st.tabs(['🔤 الكلمات','📖 الفهم والشرح','⚙️ القواعد','🎈 الأسئلة','✍️ الكتابة'])
  with tw:
   idx=st.slider('شريحة الكلمة',1,len(lesson['words']),1,key=f'w{titles.index(chosen)}')-1
   word=lesson['words'][idx]
   st.markdown(f"### {word['en']}");st.success(word['ar'])
  with tr:
   st.info(lesson['summary'])
   for line in lesson['teaching']:st.write('📗 '+line)
   st.subheader('أمثلة إضافية')
   for example in lesson['examples']:st.code(example,language=None)
  with tg:
   for name,rule,example in GRAMMAR:
    with st.expander(name):st.write(rule);st.info(example)
  with tq:
   for i,q in enumerate(lesson['questions']):
    st.write(q['q'])
    a=st.radio('اختاري',q['options'],index=None,key=f'u2_{titles.index(chosen)}_{i}')
    if st.button('صححي',key=f'c2_{titles.index(chosen)}_{i}'):
     if a is None:st.warning('اختاري إجابة')
     elif a==q['answer']:st.success('🎈 ممتاز!')
     else:st.error('💥 حاولي تاني');st.info(f"{q['answer']} | {q['note']}")
  with twrite:
   st.info(lesson['writing_task'])
   st.text_area('اكتبي محاولتك هنا',key=f"write2_{titles.index(chosen)}")
   st.caption('راجعي الجمل مع المعلمة؛ التصحيح الآلي لهذه المهمة لم يُفعّل بعد.')
with tabs[1]:show_grammar()
with tabs[2]:show_exam()
with tabs[3]:show_paragraph()
with tabs[4]:show_corrector()

