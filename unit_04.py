# -*- coding: utf-8 -*-
"""Unit 4: Egypt, My Homeland. Original teaching exercises from photographed pages.
Not a reproduction of the full textbook. Audio is not implemented.
"""
import streamlit as st
UNIT_4_TITLE = 'Unit 4: Egypt, My Homeland'
LESSONS = [{'title': 'Places in Egypt',
  'summary': 'أماكن مصر المشهورة، ودور المرشد السياحي، والحوار عن الأهرامات والمتحف وخان '
             'الخليلي.',
  'words': [{'en': 'pyramids', 'ar': 'الأهرامات'},
            {'en': 'Nile River', 'ar': 'نهر النيل'},
            {'en': 'Cairo Tower', 'ar': 'برج القاهرة'},
            {'en': 'Siwa Oasis', 'ar': 'واحة سيوة'},
            {'en': 'Egyptian Museum', 'ar': 'المتحف المصري'},
            {'en': 'Khan Al-Khalili Bazaar', 'ar': 'خان الخليلي'},
            {'en': 'tour guide', 'ar': 'مرشد سياحي'},
            {'en': 'tourists', 'ar': 'سياح'},
            {'en': 'pictures', 'ar': 'صور'},
            {'en': 'camel', 'ar': 'جمل'},
            {'en': 'treasures', 'ar': 'كنوز'},
            {'en': 'gifts', 'ar': 'هدايا'}],
  'questions': [{'q': 'Where can tourists ride camels?',
                 'options': ['Near the Pyramids', 'At a hospital', 'At school'],
                 'answer': 'Near the Pyramids',
                 'note': 'الحوار يذكر ركوب الجمال عند الأهرامات.'},
                {'q': 'Where can Ali and John see treasures?',
                 'options': ['Egyptian Museum', 'Siwa Oasis', 'Cairo Tower'],
                 'answer': 'Egyptian Museum',
                 'note': 'المتحف يضم كنوزًا تاريخية.'},
                {'q': 'Where can they buy gifts?',
                 'options': ['Khan Al-Khalili', 'The Nile', 'A hospital'],
                 'answer': 'Khan Al-Khalili',
                 'note': 'خان الخليلي سوق لشراء الهدايا.'}],
  'writing': 'اكتب ثلاث جمل عن مكان تحب زيارته في مصر.'},
 {'title': 'My City',
  'summary': 'المدرسة للتعلم، والمكتبة لاستعارة الكتب، والمستشفى للعلاج، ومكتب البريد '
             'لإرسال الرسائل والطرود.',
  'words': [{'en': 'hospital', 'ar': 'مستشفى'},
            {'en': 'school', 'ar': 'مدرسة'},
            {'en': 'library', 'ar': 'مكتبة'},
            {'en': 'shopping mall', 'ar': 'مركز تسوق'},
            {'en': 'museum', 'ar': 'متحف'},
            {'en': 'post office', 'ar': 'مكتب بريد'},
            {'en': 'borrow', 'ar': 'يستعير'},
            {'en': 'nurse', 'ar': 'ممرضة'},
            {'en': 'doctor', 'ar': 'طبيب'},
            {'en': 'letters', 'ar': 'خطابات'},
            {'en': 'packages', 'ar': 'طرود'},
            {'en': 'restaurants', 'ar': 'مطاعم'},
            {'en': 'stores', 'ar': 'متاجر'},
            {'en': 'connected', 'ar': 'على اتصال'},
            {'en': 'between', 'ar': 'بين'},
            {'en': 'behind', 'ar': 'خلف'},
            {'en': 'next to', 'ar': 'بجوار'},
            {'en': 'in front of', 'ar': 'أمام'},
            {'en': 'in', 'ar': 'داخل'},
            {'en': 'on', 'ar': 'على'}],
  'questions': [{'q': 'Where do we borrow books?',
                 'options': ['Library', 'Hospital', 'Mall'],
                 'answer': 'Library',
                 'note': 'نستعير الكتب من المكتبة.'},
                {'q': 'Where do doctors work?',
                 'options': ['Hospital', 'Post office', 'Bazaar'],
                 'answer': 'Hospital',
                 'note': 'الأطباء يعملون بالمستشفى.'},
                {'q': 'The cat is ___ two boxes.',
                 'options': ['between', 'on', 'behind'],
                 'answer': 'between',
                 'note': 'between تعني بين شيئين.'},
                {'q': 'The cat is ___ the box (inside).',
                 'options': ['in', 'on', 'next to'],
                 'answer': 'in',
                 'note': 'in تعني داخل.'}],
  'writing': 'صف غرفة أو شارعًا في ثلاث جمل باستخدام in, on, next to, behind.'},
 {'title': 'The World of Big Numbers',
  'summary': 'نتعلم قراءة الأعداد حتى المليار، وقيمة المنازل: آحاد وعشرات ومئات وآلاف '
             'وملايين ومليارات، مع تمييز صوتي p وb.',
  'words': [{'en': 'hundred', 'ar': 'مئة'},
            {'en': 'thousand', 'ar': 'ألف'},
            {'en': 'million', 'ar': 'مليون'},
            {'en': 'billion', 'ar': 'مليار'},
            {'en': 'population', 'ar': 'عدد السكان'},
            {'en': 'number', 'ar': 'عدد'},
            {'en': 'hundred million', 'ar': 'مئة مليون'},
            {'en': 'ten thousand', 'ar': 'عشرة آلاف'},
            {'en': 'pin', 'ar': 'دبوس'},
            {'en': 'bin', 'ar': 'صندوق'},
            {'en': 'pear', 'ar': 'كمثرى'},
            {'en': 'bear', 'ar': 'دب'},
            {'en': 'pan', 'ar': 'مقلاة'},
            {'en': 'ban', 'ar': 'يحظر'},
            {'en': 'pond', 'ar': 'بركة'}],
  'questions': [{'q': '1,000,000 is one ___.',
                 'options': ['million', 'billion', 'thousand'],
                 'answer': 'million',
                 'note': 'مليون يساوي ألف ألف.'},
                {'q': '1,000,000,000 is one ___.',
                 'options': ['billion', 'million', 'hundred'],
                 'answer': 'billion',
                 'note': 'المليار يساوي ألف مليون.'},
                {'q': 'Which word starts with /p/?',
                 'options': ['pan', 'bin', 'bear'],
                 'answer': 'pan',
                 'note': 'صوت p غير مجهور.'},
                {'q': 'Which word starts with /b/?',
                 'options': ['bear', 'pear', 'pan'],
                 'answer': 'bear',
                 'note': 'صوت b مجهور.'}],
  'writing': 'اكتب الأعداد 100، 1,000، 1,000,000 و1,000,000,000 بالكلمات الإنجليزية.'},
 {'title': 'Writing: A Blog',
  'summary': 'نتعلم كتابة تدوينة عن مكان مشهور، بعنوان وتاريخ ومعلومات عن الموقع والأنشطة '
             'وسبب أهمية المكان، مستوحاة من تدوينة جبل سانت كاترين.',
  'words': [{'en': 'blog', 'ar': 'مدونة'},
            {'en': 'mountain', 'ar': 'جبل'},
            {'en': 'monastery', 'ar': 'دير'},
            {'en': 'South Sinai', 'ar': 'جنوب سيناء'},
            {'en': 'tourists', 'ar': 'سياح'},
            {'en': 'colorful rocks', 'ar': 'صخور ملونة'},
            {'en': 'nature', 'ar': 'طبيعة'},
            {'en': 'adventure', 'ar': 'مغامرة'},
            {'en': 'history', 'ar': 'تاريخ'},
            {'en': 'climb', 'ar': 'يتسلق'},
            {'en': 'warm clothes', 'ar': 'ملابس دافئة'},
            {'en': 'photos', 'ar': 'صور'}],
  'questions': [{'q': 'St. Catherine Mountain is in ___.',
                 'options': ['South Sinai', 'Alexandria', 'Luxor'],
                 'answer': 'South Sinai',
                 'note': 'جبل سانت كاترين في جنوب سيناء.'},
                {'q': 'Why do visitors wear warm clothes?',
                 'options': ['It is cold', 'It is very hot', 'It rains every day'],
                 'answer': 'It is cold',
                 'note': 'الجو بارد.'},
                {'q': 'What do tourists learn about at the monastery?',
                 'options': ['History', 'Traffic', 'Sports'],
                 'answer': 'History',
                 'note': 'يزورون الدير للتعرف على تاريخه.'}],
  'writing': 'اكتب تدوينة قصيرة بعنوان وتاريخ وأربع جمل عن مكان مشهور في مصر.'},
 {'title': 'Think and Create: A Leaflet',
  'summary': 'المطوية تقدم معلومات مختصرة وجذابة عن مكان: عنوان رئيسي، عناوين فرعية، صور، '
             'وصف، ونصيحة أو دعوة للزيارة. نموذج الكتاب عن سيوة.',
  'words': [{'en': 'leaflet', 'ar': 'مطوية'},
            {'en': 'main heading', 'ar': 'عنوان رئيسي'},
            {'en': 'sub-heading', 'ar': 'عنوان فرعي'},
            {'en': 'image', 'ar': 'صورة'},
            {'en': 'description', 'ar': 'وصف'},
            {'en': 'call to action', 'ar': 'دعوة لاتخاذ إجراء'},
            {'en': 'salt lake', 'ar': 'بحيرة مالحة'},
            {'en': 'desert', 'ar': 'صحراء'},
            {'en': 'sweet dates', 'ar': 'بلح حلو'},
            {'en': 'olive oil', 'ar': 'زيت زيتون'},
            {'en': 'daytime', 'ar': 'النهار'},
            {'en': 'nighttime', 'ar': 'الليل'},
            {'en': 'jacket', 'ar': 'سترة'}],
  'questions': [{'q': 'Which is the main heading?',
                 'options': ['Welcome to Siwa!', 'Olive oil', 'Jacket'],
                 'answer': 'Welcome to Siwa!',
                 'note': 'العنوان الرئيسي يوضح المكان.'},
                {'q': 'What can tourists see in Siwa?',
                 'options': ['Salt lakes', 'Snow mountains', 'Skyscrapers'],
                 'answer': 'Salt lakes',
                 'note': 'المطوية تعرض البحيرات المالحة.'},
                {'q': 'What should visitors bring at night?',
                 'options': ['A jacket', 'A swimsuit only', 'A school bag'],
                 'answer': 'A jacket',
                 'note': 'المطوية تنصح بسترة لليل.'},
                {'q': 'What does a call to action do?',
                 'options': ['Invites the reader', 'Lists grammar rules', 'Counts numbers'],
                 'answer': 'Invites the reader',
                 'note': 'الدعوة تشجع القارئ على زيارة المكان.'}],
  'writing': 'صمم نص مطوية قصيرة عن مكان في مصر: عنوان، ما نراه، الطعام، الملابس، دعوة '
             'للزيارة.'}]

def render_unit4():
    st.header(UNIT_4_TITLE)
    names = [x['title'] for x in LESSONS]
    choice = st.selectbox('اختاري درس الوحدة الرابعة', names, key='u4_lesson')
    index = names.index(choice)
    lesson = LESSONS[index]
    words, reading, grammar, quiz, writing = st.tabs(['🔤 الكلمات','📖 الشرح','⚙️ الجرامر والنطق','🎈 الأسئلة','✍️ الكتابة'])
    with words:
        n = st.slider('شريحة الكلمة', 1, len(lesson['words']), 1, key=f'u4_slide_{index}')-1
        word = lesson['words'][n]
        st.markdown(f"### {word['en']}")
        st.success(word['ar'])
    with reading:
        st.info(lesson['summary'])
    with grammar:
        if index == 1:
            st.markdown('**Prepositions of Place**')
            for en, ar in [('in','داخل'),('on','على'),('in front of','أمام'),('behind','خلف'),('next to','بجوار'),('between','بين')]:
                st.write(f'{en}: {ar}')
            st.info('The cat is between the boxes. القطة بين الصندوقين.')
        elif index == 2:
            st.write('1,000 = one thousand | 1,000,000 = one million | 1,000,000,000 = one billion')
            st.info('/p/ صوت غير مجهور مثل pin، و/b/ صوت مجهور مثل bin.')
        elif index == 3:
            st.write('Blog: Title → Date → Place → Activities → Conclusion')
        elif index == 4:
            st.write('Leaflet: Main heading → Sub-headings → Images → Description → Call to action')
        else:
            st.info('نتدرب على وصف الأماكن والجمل القصيرة عن الزيارة.')
    with quiz:
        for i,q in enumerate(lesson['questions']):
            st.markdown(f"**{i+1}. {q['q']}**")
            answer = st.radio('اختاري', q['options'], index=None, key=f'u4_q_{index}_{i}', label_visibility='collapsed')
            if st.button('صححي',key=f'u4_check_{index}_{i}'):
                if answer is None:st.warning('اختاري إجابة أولًا.')
                elif answer == q['answer']:st.success('🎈 ممتاز!')
                else:
                    st.error('💥 حاولي تاني')
                    st.info(f"الصحيح: {q['answer']} | {q['note']}")
    with writing:
        st.info(lesson['writing'])
        st.text_area('اكتبي محاولتك بالإنجليزية', key=f'u4_write_{index}')
        st.caption('التصحيح الآلي للكتابة لم يُفعل بعد.')

