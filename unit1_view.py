# -*- coding: utf-8 -*-
"""Interactive presentation for the verified portion of Unit 1, Lesson 1."""
import streamlit as st
from unit_01 import UNIT


def render_unit1():
    st.header(UNIT.get('title', 'Unit 1'))
    st.caption('الدرس الأول فقط. بقية دروس الوحدة تحتاج مراجعة مع صفحات كتاب المدرسة.')
    tabs = st.tabs(['📚 الكلمات', '💬 التعبيرات', '📖 الشرح والقراءة', '🎯 الأسئلة', '✍️ الكتابة'])
    with tabs[0]:
        words = UNIT.get('words', [])
        if words:
            i = st.slider('بطاقة الكلمات', 1, len(words), 1, key='unit1_card') - 1
            word = words[i]
            st.info(f"### {word['en']}\n**{word['ar']}**\n\n✏️ {word.get('example','')}")
            with st.expander('عرض جميع الكلمات'):
                for w in words:
                    st.markdown(f"**{w['en']}**: {w['ar']}  \n*{w.get('example','')}*")
        else:
            st.warning('لم تُضاف كلمات لهذا الدرس.')
    with tabs[1]:
        for en, ar in UNIT.get('expressions', []):
            st.write(f'**{en}** : {ar}')
    with tabs[2]:
        st.subheader('شرح الدرس')
        for item in UNIT.get('explanation', []):
            st.write('✅ ' + item)
        st.subheader('ملخص القراءة')
        st.info(UNIT.get('reading', 'لم تُضف قطعة قراءة بعد.'))
        st.caption('الملخص العربي ليس بديلًا عن قراءة النص الإنجليزي في الكتاب.')
    with tabs[3]:
        questions = UNIT.get('questions', [])
        if questions:
            with st.form('unit1_quiz'):
                answers = []
                for i, q in enumerate(questions):
                    answers.append(st.radio(f"{i+1}. {q['q']}", q['options'], index=None, key=f'unit1_answer_{i}'))
                submitted = st.form_submit_button('✅ صحح إجاباتي', use_container_width=True)
            if submitted:
                if any(a is None for a in answers):
                    st.warning('جاوب على كل الأسئلة الأول.')
                else:
                    score = sum(a == q['answer'] for a, q in zip(answers, questions))
                    st.success(f'درجتك: {score} من {len(questions)}')
                    st.progress(score / len(questions))
                    for i, (answer, q) in enumerate(zip(answers, questions), 1):
                        st.write(f"{'✅' if answer == q['answer'] else '❌'} {i}. الإجابة: **{q['answer']}** | {q.get('note', '')}")
                    if score == len(questions):
                        st.balloons()
    with tabs[4]:
        st.subheader('أكمل الجمل')
        items = UNIT.get('writing', [])
        if items:
            with st.form('unit1_writing'):
                answers = [st.text_input(f'{i+1}. {prompt}', key=f'unit1_write_{i}') for i, (prompt, _, _) in enumerate(items)]
                submitted = st.form_submit_button('✅ صحح الجمل')
            if submitted:
                score = 0
                for i, ((prompt, correct, note), answer) in enumerate(zip(items, answers), 1):
                    ok = answer.strip().casefold() == correct.casefold()
                    score += ok
                    st.write(f"{'✅' if ok else '❌'} {i}. **{correct}** | {note}")
                st.success(f'النتيجة: {score} من {len(items)}')
        st.subheader('اكتب عن حواسك')
        st.info('Example: I see with my eyes. I hear with my ears. I smell with my nose.')
        paragraph = st.text_area('اكتب 3 إلى 5 جمل من عندك', key='unit1_paragraph')
        if st.button('🔍 فحص مبدئي', key='unit1_paragraph_check'):
            if not paragraph.strip():
                st.warning('اكتب جملة أولًا.')
            else:
                count = len(paragraph.split())
                st.write(f'عدد الكلمات: {count}')
                st.write('✅ بدأت بحرف كبير' if paragraph.lstrip()[0].isupper() else '💡 ابدأ بحرف كبير')
                st.write('✅ وضعت علامة نهاية' if paragraph.rstrip()[-1] in '.!?' else '💡 ضع نقطة في نهاية الجملة')
                st.caption('فحص مبدئي، وليس تصحيحًا شاملًا للقواعد.')


def render():
    render_unit1()

