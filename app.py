import streamlit as st
from unit_01 import UNIT
from grammar import show_grammar
from exams import show_exam
from paragraph import show_paragraph
from ai_corrector import show_corrector
from subscriptions import sidebar

st.set_page_config(page_title="منصة الأستاذة اعتماد السيد أحمد متولي", page_icon="🇬🇧", layout="wide")
st.markdown("""<style> .stApp {background:#f4f9ff;color:#172b4d} h1,h2,h3,p,label {color:#172b4d!important} div[data-testid='stMarkdownContainer'] {font-size:1.13rem} </style>""", unsafe_allow_html=True)
st.title("🇬🇧 منصة الأستاذة اعتماد السيد أحمد متولي")
st.caption("اللغة الإنجليزية | الصف الرابع الابتدائي | الترم الأول 2026/2027")
st.info("📞 الاشتراك والمحفظة: 01227125491 | نموذج أولي للتجربة قبل إدخال المنهج المعتمد بالكامل")
sidebar()
tabs=st.tabs(["📖 الوحدات", "📘 الجرامر", "📝 الاختبارات", "✍️ تعلم البراجراف", "📸 المصحح الذكي"])
with tabs[0]:
 st.header(UNIT['title'])
 st.warning("هذه أمثلة توضيحية وليست نقلًا معتمدًا من كتاب الوزارة.")
 for word in UNIT['words']:
  st.markdown(f"**{word['en']}** : {word['ar']}")
 st.subheader("تدريب الكلمات")
 for i,q in enumerate(UNIT['questions']):
  answer=st.radio(q['q'],q['options'],index=None,key=f'w{i}')
  if st.button('تحقق',key=f'check{i}'):
   if answer is None: st.warning('اختار إجابة أولًا')
   elif answer==q['answer']: st.success('🎈 ممتاز! إجابة صحيحة')
   else: st.error(f"💥 حاول مرة ثانية. الإجابة: {q['answer']} | {q['note']}")
with tabs[1]: show_grammar()
with tabs[2]: show_exam()
with tabs[3]: show_paragraph()
with tabs[4]: show_corrector()
