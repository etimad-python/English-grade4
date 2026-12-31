import streamlit as st
from unit_01 import UNIT
from unit_02 import LESSONS as UNIT2_LESSONS, GRAMMAR, UNIT_2_TITLE
from unit_03 import render_unit3
from unit_04 import render_unit4
from grammar import show_grammar
from exams import show_exam
from paragraph import show_paragraph
from ai_corrector import show_corrector
from subscriptions import sidebar

st.set_page_config(page_title='منصة الأستاذة اعتماد السيد أحمد متولي', page_icon='🇬🇧', layout='wide')
st.markdown('<style>.stApp{background:#f4f9ff;color:#172b4d}h1,h2,h3,p,label{color:#172b4d!important}</style>', unsafe_allow_html=True)
st.title('🇬🇧 منصة الأستاذة اعتماد السيد أحمد متولي')
st.caption('الصف الرابع الابتدائي | اللغة الإنجليزية | الترم الأول 2026/2027')
st.info('📞 الاشتراك والمحفظة: 01227125491 | نسخة تعليمية قيد الإعداد')
sidebar()
tabs = st.tabs(['📚 الوحدات', '📘 الجرامر', '📝 الاختبارات', '✍️ البراجراف', '📸 المصحح الذكي'])
with tabs[0]:
    selected = st.selectbox('اختاري الوحدة', ['Unit 1: The Five Senses', 'Unit 2: My Community', 'Unit 3: Animals in Our World', 'Unit 4: Egypt, My Homeland'])
    if selected.startswith('Unit 4'):
        render_unit4()
    elif selected.startswith('Unit 3'):
        render_unit3()
    elif selected.startswith('Unit 2'):
        st.header(UNIT_2_TITLE)
        names = [lesson['title'] for lesson in UNIT2_LESSONS]
        index = names.index(st.selectbox('اختاري الدرس', names))
        lesson = UNIT2_LESSONS[index]
        st.info(lesson['summary'])
        for line in lesson.get('teaching', []):
            st.write(line)
        for word in lesson['words']:
            st.markdown(f"**{word['en']}** : {word['ar']}")
        for i, q in enumerate(lesson['questions']):
            answer = st.radio(q['q'], q['options'], index=None, key=f'u2_{index}_{i}')
            if st.button('تصحيح', key=f'c2_{index}_{i}'):
                if answer is None:
                    st.warning('اختاري إجابة')
                elif answer == q['answer']:
                    st.success('🎈 ممتاز!')
                else:
                    st.error('💥 حاولي مرة ثانية')
                    st.info(f"{q['answer']} | {q['note']}")
        st.text_area('تدريب الكتابة', key=f'u2_write_{index}')
    else:
        st.header(UNIT['title'])
        for word in UNIT['words']:
            st.markdown(f"**{word['en']}** : {word['ar']}")
        for i, q in enumerate(UNIT['questions']):
            answer = st.radio(q['q'], q['options'], index=None, key=f'u1_{i}')
            if st.button('تصحيح', key=f'c1_{i}'):
                if answer is None:
                    st.warning('اختاري إجابة')
                elif answer == q['answer']:
                    st.success('🎈 ممتاز!')
                else:
                    st.error('💥 حاولي مرة ثانية')
                    st.info(f"{q['answer']} | {q['note']}")
with tabs[1]:
    show_grammar()
with tabs[2]:
    show_exam()
with tabs[3]:
    show_paragraph()
with tabs[4]:
    show_corrector()

