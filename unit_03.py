# -*- coding: utf-8 -*-
"""Unit 3 educational module, based on user-provided images of pages 39-56.
Exercises and summaries are original, not reproductions of textbook passages.
"""
import streamlit as st
UNIT_3_TITLE = 'Unit 3: Animals in Our World'
LESSONS = [{'title': 'Let’s Meet the Animals!',
  'summary': 'نتعرف على الحيوانات وصفاتها وأفعالها، ثم نفهم حوار عمر ونادية عن حديقة '
             'الغابة ووالد نادية المرشد.',
  'words': [{'en': 'lion', 'ar': 'أسد'},
            {'en': 'monkey', 'ar': 'قرد'},
            {'en': 'elephant', 'ar': 'فيل'},
            {'en': 'giraffe', 'ar': 'زرافة'},
            {'en': 'zebra', 'ar': 'حمار وحشي'},
            {'en': 'bear', 'ar': 'دب'},
            {'en': 'forest guide', 'ar': 'مرشد الغابة'},
            {'en': 'visitors', 'ar': 'زوار'},
            {'en': 'trunk', 'ar': 'خرطوم'},
            {'en': 'striped', 'ar': 'مخطط'},
            {'en': 'spotted', 'ar': 'منقط'},
            {'en': 'thick', 'ar': 'سميك'},
            {'en': 'fur', 'ar': 'فراء'},
            {'en': 'claws', 'ar': 'مخالب'},
            {'en': 'hunt', 'ar': 'يصطاد'},
            {'en': 'climb', 'ar': 'يتسلق'},
            {'en': 'catch', 'ar': 'يمسك'},
            {'en': 'leaves', 'ar': 'أوراق'}],
  'questions': [{'q': 'Nadia’s father works as a ___.',
                 'options': ['forest guide', 'doctor', 'pilot'],
                 'answer': 'forest guide',
                 'note': 'والد نادية مرشد في حديقة الغابة.'},
                {'q': 'Which animal has a long neck?',
                 'options': ['giraffe', 'bear', 'monkey'],
                 'answer': 'giraffe',
                 'note': 'الزرافة لها رقبة طويلة.'},
                {'q': 'Monkeys ___ trees.',
                 'options': ['climb', 'drinks', 'flies'],
                 'answer': 'climb',
                 'note': 'القرود تتسلق الأشجار.'},
                {'q': 'Lions often hunt at ___.',
                 'options': ['night', 'school', 'breakfast'],
                 'answer': 'night',
                 'note': 'ورد في الحوار أنها تصطاد غالبًا ليلًا.'},
                {'q': 'A zebra has a ___ coat.',
                 'options': ['striped', 'spotted', 'yellow'],
                 'answer': 'striped',
                 'note': 'جسم الحمار الوحشي مخطط.'}],
  'writing': 'اكتب 4 جمل تصف حيوانًا: الاسم، الشكل، الطعام، وعادة يومية.'},
 {'title': 'Taking Care of Animals',
  'summary': 'نتعلم احتياجات الحيوانات ودور الأطباء البيطريين وحراس الغابات وأصحاب '
             'الحيوانات. نشرح المقارنة بين شيئين.',
  'words': [{'en': 'vet', 'ar': 'طبيب بيطري'},
            {'en': 'owner', 'ar': 'مالك'},
            {'en': 'forest officer', 'ar': 'حارس غابات'},
            {'en': 'healthy', 'ar': 'صحي'},
            {'en': 'safe', 'ar': 'آمن'},
            {'en': 'special care', 'ar': 'رعاية خاصة'},
            {'en': 'space', 'ar': 'مساحة'},
            {'en': 'challenge', 'ar': 'تحدٍ'},
            {'en': 'protect', 'ar': 'يحمي'},
            {'en': 'exercise', 'ar': 'تمرين'},
            {'en': 'rabbit', 'ar': 'أرنب'},
            {'en': 'kindness', 'ar': 'لطف'},
            {'en': 'bigger', 'ar': 'أكبر'},
            {'en': 'stronger', 'ar': 'أقوى'},
            {'en': 'taller', 'ar': 'أطول'},
            {'en': 'cleaner', 'ar': 'أنظف'},
            {'en': 'healthier', 'ar': 'أكثر صحة'}],
  'questions': [{'q': 'Elephants need ___ spaces than monkeys.',
                 'options': ['bigger', 'smaller', 'shorter'],
                 'answer': 'bigger',
                 'note': 'الفيلة تحتاج مساحات أكبر.'},
                {'q': 'Who checks animal health?',
                 'options': ['vets', 'tourists', 'drivers'],
                 'answer': 'vets',
                 'note': 'الأطباء البيطريون يفحصون صحة الحيوانات.'},
                {'q': 'Pets need ___ care.',
                 'options': ['daily', 'yearly', 'never'],
                 'answer': 'daily',
                 'note': 'الحيوانات الأليفة تحتاج رعاية يومية.'},
                {'q': 'The comparative of healthy is ___.',
                 'options': ['healthier', 'healthyer', 'healthiest'],
                 'answer': 'healthier',
                 'note': 'نحوّل y إلى ier.'},
                {'q': 'We need ___ water for animals.',
                 'options': ['clean', 'dirty', 'salty'],
                 'answer': 'clean',
                 'note': 'الماء النظيف يساعد الحيوانات.'}],
  'writing': 'اكتب مقارنة بين حيوانين باستخدام bigger / taller / stronger وthan.'},
 {'title': 'The Old Lion and the Fox',
  'summary': 'ملخص أصلي: أسد عجوز تظاهر بالمرض لجذب الحيوانات إلى كهفه. ثعلب حكيم لاحظ '
             'آثار الأقدام الداخلة وعدم وجود آثار خارجة، فلم يقع في الخدعة. العبرة: نتعلم '
             'من أخطاء الآخرين.',
  'words': [{'en': 'old', 'ar': 'عجوز'},
            {'en': 'weak', 'ar': 'ضعيف'},
            {'en': 'hunt', 'ar': 'يصطاد'},
            {'en': 'clever', 'ar': 'ذكي'},
            {'en': 'trick', 'ar': 'خدعة'},
            {'en': 'pretend', 'ar': 'يتظاهر'},
            {'en': 'cave', 'ar': 'كهف'},
            {'en': 'sick', 'ar': 'مريض'},
            {'en': 'wise', 'ar': 'حكيم'},
            {'en': 'footprints', 'ar': 'آثار أقدام'},
            {'en': 'entrance', 'ar': 'مدخل'},
            {'en': 'mistake', 'ar': 'خطأ'},
            {'en': 'learn', 'ar': 'يتعلم'},
            {'en': 'frown', 'ar': 'يعبس'},
            {'en': 'drum', 'ar': 'طبلة'},
            {'en': 'plant', 'ar': 'نبات'},
            {'en': 'fruit', 'ar': 'فاكهة'}],
  'questions': [{'q': 'The lion pretended to be ___.',
                 'options': ['sick', 'young', 'friendly'],
                 'answer': 'sick',
                 'note': 'تظاهر الأسد بالمرض.'},
                {'q': 'What did the fox notice?',
                 'options': ['Footprints going in only', 'A river', 'A tree'],
                 'answer': 'Footprints going in only',
                 'note': 'لاحظ آثارًا داخلة دون آثار خارجة.'},
                {'q': 'The fox was ___.',
                 'options': ['wise', 'careless', 'sleepy'],
                 'answer': 'wise',
                 'note': 'الثعلب حكيم لأنه فكّر في الدليل.'},
                {'q': 'Which word begins with /fr/?',
                 'options': ['fruit', 'drum', 'plant'],
                 'answer': 'fruit',
                 'note': 'fruit تبدأ بـ fr.'},
                {'q': 'Which word begins with /pl/?',
                 'options': ['plant', 'draw', 'frown'],
                 'answer': 'plant',
                 'note': 'plant تبدأ بـ pl.'}],
  'writing': 'اكتب 3 جمل تلخص القصة وجملة عن الدرس المستفاد.'},
 {'title': 'Writing: A Research Report',
  'summary': 'التقرير الجيد يحتوي على عنوان ومقدمة وحقائق وأمثلة وحلول وخاتمة. نتدرب على '
             'وصف حيوان مهدد بالانقراض دون اختراع أعداد أو حقائق غير موثقة.',
  'words': [{'en': 'research', 'ar': 'بحث'},
            {'en': 'report', 'ar': 'تقرير'},
            {'en': 'endangered', 'ar': 'مهدد بالانقراض'},
            {'en': 'species', 'ar': 'أنواع'},
            {'en': 'Arabian leopard', 'ar': 'النمر العربي'},
            {'en': 'Red Sea dugong', 'ar': 'الأطوم البحري'},
            {'en': 'habitat', 'ar': 'موطن طبيعي'},
            {'en': 'pollution', 'ar': 'تلوث'},
            {'en': 'fishing nets', 'ar': 'شباك صيد'},
            {'en': 'protect', 'ar': 'يحمي'},
            {'en': 'facts', 'ar': 'حقائق'},
            {'en': 'introduction', 'ar': 'مقدمة'},
            {'en': 'solution', 'ar': 'حل'},
            {'en': 'conclusion', 'ar': 'خاتمة'}],
  'questions': [{'q': 'A good report starts with a clear ___.',
                 'options': ['title', 'joke', 'question mark'],
                 'answer': 'title',
                 'note': 'العنوان يوضح موضوع التقرير.'},
                {'q': 'Which is a solution?',
                 'options': ['Stop pollution', 'Destroy habitats', 'Throw trash'],
                 'answer': 'Stop pollution',
                 'note': 'تقليل التلوث يحمي الحيوانات.'},
                {'q': 'The Red Sea dugong is a ___ animal.',
                 'options': ['sea', 'desert', 'farm'],
                 'answer': 'sea',
                 'note': 'الأطوم حيوان بحري.'},
                {'q': 'Facts in a report should be ___.',
                 'options': ['checked', 'invented', 'random'],
                 'answer': 'checked',
                 'note': 'نتحقق من صحة المعلومات.'},
                {'q': 'A report should end with a ___.',
                 'options': ['conclusion', 'new title', 'shopping list'],
                 'answer': 'conclusion',
                 'note': 'الخاتمة تلخص الفكرة.'}],
  'writing': 'اكتب تقريرًا صغيرًا بعنوان، مقدمة، معلومتين متحققتين، حلّين وخاتمة.'},
 {'title': 'Think and Create: A Collage',
  'summary': 'نصنع لوحة مجمعة عن الحيوانات المهددة بالانقراض باستخدام صور أو رسومات، ونشرح '
             'للزملاء سبب اختيارنا لها.',
  'words': [{'en': 'collage', 'ar': 'لوحة مجمعة'},
            {'en': 'artwork', 'ar': 'عمل فني'},
            {'en': 'cut', 'ar': 'يقص'},
            {'en': 'paste', 'ar': 'يلصق'},
            {'en': 'glue', 'ar': 'صمغ / يلصق'},
            {'en': 'photos', 'ar': 'صور'},
            {'en': 'paper', 'ar': 'ورق'},
            {'en': 'cloth', 'ar': 'قماش'},
            {'en': 'drawings', 'ar': 'رسومات'},
            {'en': 'feedback', 'ar': 'ملاحظات'}],
  'questions': [{'q': 'A collage is a kind of ___.',
                 'options': ['artwork', 'exam', 'dictionary'],
                 'answer': 'artwork',
                 'note': 'الكولاج عمل فني.'},
                {'q': 'We use glue to ___.',
                 'options': ['paste', 'hunt', 'swim'],
                 'answer': 'paste',
                 'note': 'نستخدم الصمغ للصق الصور.'},
                {'q': 'First, we choose ___.',
                 'options': ['pictures', 'traffic', 'numbers'],
                 'answer': 'pictures',
                 'note': 'نختار الصور قبل لصقها.'},
                {'q': 'We can ask our partner for ___.',
                 'options': ['feedback', 'money', 'food'],
                 'answer': 'feedback',
                 'note': 'نطلب ملاحظات لتحسين العمل.'}],
  'writing': 'اكتب وصفًا من 3 جمل للوحة حيوانات مهددة بالانقراض.'}]

def render_unit3():
    st.header(UNIT_3_TITLE)
    st.caption('خمسة دروس ومراجعة تفاعلية، مبنية على صور كتاب المدرسة. التدريبات إضافية من إعداد المنصة.')
    names = [lesson['title'] for lesson in LESSONS]
    choice = st.selectbox('اختاري درس الوحدة الثالثة', names, key='u3_lesson')
    lesson_id = names.index(choice)
    lesson = LESSONS[lesson_id]
    vocab, explanation, grammar, practice, writing = st.tabs([
        '🔤 الكلمات', '📖 شرح الدرس', '⚙️ الجرامر والنطق', '🎈 الأسئلة', '✍️ الكتابة'])
    with vocab:
        n = st.slider('شريحة الكلمات', 1, len(lesson['words']), 1, key=f'u3_slide_{lesson_id}') - 1
        word = lesson['words'][n]
        st.markdown(f"### {word['en']}")
        st.success(word['ar'])
        st.caption(f"الكلمة {n+1} من {len(lesson['words'])}")
    with explanation:
        st.info(lesson['summary'])
        if lesson_id == 2:
            st.markdown('**العبرة:** نتعلم من أخطاء الآخرين وننتبه للأدلة قبل اتخاذ القرار.')
    with grammar:
        if lesson_id in (0, 1, 4):
            st.markdown('### Comparative adjectives | صفات المقارنة')
            st.write('نقارن بين شيئين: adjective + er + than. مثال: A giraffe is taller than a zebra.')
            st.write('short → shorter | big → bigger | safe → safer | healthy → healthier')
            st.info('big: نضاعف الحرف الأخير. safe: نضيف r. healthy: نحول y إلى ier.')
        if lesson_id == 2:
            st.markdown('### Blends | مزج الأصوات')
            st.write('fr: fruit / frown | dr: drum / draw | pl: plant / plane')
        if lesson_id == 3:
            st.markdown('### Report structure | عناصر التقرير')
            st.write('Title → Introduction → Facts → Examples → Solutions → Conclusion')
        if lesson_id == 4:
            st.markdown('### Sequence words | كلمات الترتيب')
            st.write('First: أولًا | Then: ثم | Finally: أخيرًا')
    with practice:
        for i, q in enumerate(lesson['questions']):
            st.markdown(f"**{i+1}. {q['q']}**")
            answer = st.radio('اختاري الإجابة', q['options'], index=None,
                              key=f'u3_q_{lesson_id}_{i}', label_visibility='collapsed')
            if st.button('صححي إجابتي', key=f'u3_check_{lesson_id}_{i}'):
                if answer is None:
                    st.warning('اختاري إجابة أولًا.')
                elif answer == q['answer']:
                    st.success('🎈 ممتاز! إجابة صحيحة')
                else:
                    st.error('💥 محاولة غير صحيحة، نتعلم ونحاول تاني!')
                    st.info(f"الصحيح: {q['answer']} | الشرح: {q['note']}")
    with writing:
        st.info(lesson['writing'])
        st.text_area('اكتبي إجابتك بالإنجليزية', key=f'u3_write_{lesson_id}')
        st.caption('مساحة للتدريب؛ التصحيح الآلي لهذه المهمة غير مفعل بعد.')
    st.divider()
    with st.expander('🏆 مراجعة الوحدة الثالثة'):
        review = [
            ('A giraffe is ___ than a zebra.', ['taller', 'tallest', 'tall'], 'taller', 'نقارن بين حيوانين.'),
            ('The fox saw ___ going into the cave.', ['footprints', 'flowers', 'books'], 'footprints', 'لاحظ آثار الأقدام.'),
            ('Which blend begins drum?', ['dr', 'fr', 'pl'], 'dr', 'drum تبدأ بـ dr.'),
            ('A vet checks animals’ ___.', ['health', 'tickets', 'cars'], 'health', 'الطبيب البيطري يهتم بالصحة.'),
            ('A research report needs a ___.', ['title', 'song', 'ticket'], 'title', 'التقرير يبدأ بعنوان واضح.')]
        with st.form('unit3_final_exam'):
            answers = [st.radio(q, options, index=None, key=f'u3_final_{i}')
                       for i, (q, options, correct, note) in enumerate(review)]
            submitted = st.form_submit_button('تصحيح المراجعة')
        if submitted:
            score = sum(answer == item[2] for answer, item in zip(answers, review))
            st.metric('النتيجة', f'{score} / {len(review)}')
            for i, (answer, item) in enumerate(zip(answers, review), 1):
                if answer != item[2]:
                    st.info(f"السؤال {i}: الصحيح {item[2]}. {item[3]}")
            if score == len(review):
                st.balloons()

