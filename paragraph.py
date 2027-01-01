# -*- coding: utf-8 -*-
"""Guided paragraph writing for Egyptian Grade 4 English, first term."""
import re
import streamlit as st

TOPICS = {
    'Unit 1 | My Five Senses': {
        'prompt':'Write about how your five senses help you.',
        'words':['eyes','ears','nose','tongue','hands','see','hear','smell','taste','touch'],
        'steps':['I have five senses.','I use my eyes to see.','I use my ears to hear.','My senses help me every day.'],
        'example':'I have five senses. I use my eyes to see colors. I use my ears to hear sounds. My senses help me learn about the world.'},
    'Unit 1 | Healthy Habits': {
        'prompt':'Write about your healthy habits.',
        'words':['healthy','food','water','exercise','sleep','wash','every day'],
        'steps':['I want to be healthy.','I eat healthy food.','I drink water and exercise.','I sleep well every night.'],
        'example':'I want to be healthy. I eat vegetables and fruit. I drink water every day. I exercise and sleep well.'},
    'Unit 2 | My Community': {
        'prompt':'Write about how you help your community.',
        'words':['community','neighbor','clean','street','trash','help','volunteer'],
        'steps':['I love my community.','I help my neighbors.','I put trash in the bin.','We keep our streets clean.'],
        'example':'I love my community. I help my neighbors. I put trash in the bin. We keep our streets clean together.'},
    'Unit 3 | My Favorite Animal': {
        'prompt':'Write about an animal you like.',
        'words':['giraffe','lion','elephant','zebra','tall','big','beautiful','live'],
        'steps':['My favorite animal is the giraffe.','It has a long neck.','It is taller than a zebra.','I like this animal very much.'],
        'example':'My favorite animal is the giraffe. It has a long neck. It is taller than a zebra. I think giraffes are beautiful.'},
    'Unit 4 | Egypt, My Homeland': {
        'prompt':'Write about a place in Egypt.',
        'words':['Egypt','pyramids','Cairo Tower','Siwa Oasis','beautiful','visit','history'],
        'steps':['I love Egypt.','Egypt has many beautiful places.','I want to visit the pyramids.','I am proud of my country.'],
        'example':'I love Egypt. It has many beautiful places. The pyramids are famous. I want to visit them with my family.'},
    'Unit 5 | My Dream Job': {
        'prompt':'Write about the job you want to do.',
        'words':['doctor','teacher','engineer','nurse','help','work','people','future'],
        'steps':['I want to be a doctor.','Doctors help sick people.','I want to help others.','I will study hard.'],
        'example':'I want to be a doctor. Doctors help sick people. I want to help my community. I will study hard to reach my dream.'},
    'Unit 6 | A Kind Friend': {
        'prompt':'Write about kindness and friendship.',
        'words':['kind','friend','help','sorry','school','bullying','happy'],
        'steps':['A good friend is kind.','We help each other.','We do not laugh at others.','Kindness makes our school better.'],
        'example':'A good friend is kind. We help each other at school. We do not laugh at others. Kindness makes everyone happy.'},
    'Unit 6 | A Letter from Wanda': {
        'prompt':'Imagine you are Wanda. Write a short reply to Peggy and Maddie.',
        'words':['Dear','letter','thank you','happy','school','drawings','best wishes'],
        'steps':['Dear Peggy and Maddie,','Thank you for your letter.','I am happy at my new school.','Please keep my drawings.','Best wishes, Wanda'],
        'example':'Dear Peggy and Maddie,\nThank you for your letter. I am happy at my new school. Please keep my drawings.\nBest wishes,\nWanda'},
}

def _sentences(text):
    return [s.strip() for s in re.split(r'[.!?]+',text) if s.strip()]

def show_paragraph():
    st.header('✍️ مدرسة كتابة البراجراف | Grade 4')
    st.caption('نتعلم الكتابة خطوة بخطوة، ثم نراجع الشكل العام. التصحيح اللغوي المتقدم موجود في تبويب المصحح الذكي.')
    topic=st.selectbox('📚 اختار موضوع الكتابة',list(TOPICS),key='paragraph_topic')
    data=TOPICS[topic]
    st.info('🎯 '+data['prompt'])
    st.subheader('1️⃣ بنك الكلمات')
    st.write(' • '.join(data['words']))
    st.subheader('2️⃣ ابنِ فقرتك جملة جملة')
    st.write('اقرأ الجمل الإرشادية، ثم اكتب جملًا من عندك:')
    for i,line in enumerate(data['steps'],1): st.write(f'{i}. {line}')
    with st.expander('💡 نموذج استرشادي للتعلم (افتحه بعد المحاولة)'):
        st.write(data['example'])
    st.subheader('3️⃣ اكتب بنفسك')
    text=st.text_area('اكتب فقرتك أو خطابك هنا',height=180,key='paragraph_draft_'+str(list(TOPICS).index(topic)),placeholder='Start writing in English...')
    if st.button('🔍 راجع كتابتي',key='paragraph_review'):
        if not text.strip():
            st.warning('اكتب جملة واحدة على الأقل علشان نبدأ المراجعة 🌟')
            return
        words=re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?",text)
        sentences=_sentences(text)
        is_letter='Letter' in topic
        checks=[('كتبت عددًا مناسبًا من الكلمات (20 كلمة على الأقل)',len(words)>=20),
                ('بدأت الكتابة بحرف إنجليزي كبير',bool(re.match(r'[A-Z]',text.lstrip()))),
                ('استخدمت علامات نهاية الجمل',any(mark in text for mark in '.!?')),
                ('استخدمت بعض كلمات الموضوع',sum(bool(re.search(r'\b'+re.escape(w)+r'\b',text,re.I)) for w in data['words'])>=2)]
        if is_letter:
            checks.append(('بدأت الخطاب بتحية Dear',text.lstrip().lower().startswith('dear')))
            checks.append(('أنهيت الخطاب بتوقيع',any(w in text.lower() for w in ['best wishes','wanda','love,'])))
        else:
            checks.append(('كتبت 4 جمل على الأقل',len(sentences)>=4))
        st.success(f'📊 عدد الكلمات الإنجليزية: {len(words)} | عدد الجمل التقريبي: {len(sentences)}')
        for label,ok in checks: st.write(('✅ ' if ok else '💡 ')+label)
        st.progress(sum(ok for _,ok in checks)/len(checks))
        st.caption('هذه مراجعة شكلية وإرشادية، ولا تثبت صحة الجرامر أو الإملاء أو المعنى.')
    st.divider()
    st.markdown('**🌟 تذكّر:** ابدأ بفكرة واضحة، واكتب جملًا قصيرة، واستخدم الحرف الكبير وعلامة النقطة.')

def render(): show_paragraph()
def main(): show_paragraph()
if __name__=='__main__':
    st.set_page_config(page_title='Paragraph Writing Grade 4',page_icon='✍️')
    show_paragraph()

