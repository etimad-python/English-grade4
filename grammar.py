# -*- coding: utf-8 -*-
"""Interactive grammar review for Grade 4 English, first term."""
import streamlit as st

LESSONS = {
    'Unit 1 | Present Simple (Affirmative)': {
        'explain': 'نستخدم المضارع البسيط للحقائق والعادات. مع I / you / we / they نستخدم الفعل كما هو، ومع he / she / it نضيف غالبًا s أو es.',
        'rules': ['I play every day.', 'She plays every day.', 'He watches TV.', 'My mother goes to work.'],
        'tip': 'مع he / she / it نضيف s أو es غالبًا. مثال: go → goes.',
        'questions': [('She ____ to school every day.', ['go','goes','going'], 'goes'), ('I ____ English.', ['like','likes','liking'],'like'), ('He ____ TV.', ['watch','watches','watching'],'watches'), ('They ____ football.', ['plays','play','playing'],'play'), ('My father ____ in a hospital.', ['work','works','working'],'works')]
    },
    'Unit 2 | Present Simple (Negative & Questions)': {
        'explain': 'النفي: I / you / we / they + do not (don’t) + المصدر. و he / she / it + does not (doesn’t) + المصدر. السؤال يبدأ بـ Do أو Does.',
        'rules': ['I do not play tennis.', 'She does not play tennis.', 'Do you help your neighbor?', 'Does he clean the street?'],
        'tip': 'بعد doesn’t و Does نستخدم الفعل من غير s.',
        'questions': [('She ____ not like trash.', ['do','does','is'],'does'), ('____ you help your neighbor?', ['Do','Does','Is'],'Do'), ('Does he ____ English?', ['speaks','speak','speaking'],'speak'), ('They ____ not work here.', ['does','do','is'],'do'), ('____ she clean her room?', ['Does','Do','Are'],'Does')]
    },
    'Unit 3 | Comparative Adjectives': {
        'explain': 'نستخدم المقارنة بين شيئين. الصفات القصيرة غالبًا نضيف لها er + than، والصفات الطويلة نستخدم more + adjective + than.',
        'rules': ['A lion is bigger than a fox.', 'A giraffe is taller than a zebra.', 'This animal is more beautiful than that one.', 'A rabbit is smaller than an elephant.'],
        'tip': 'big → bigger، happy → happier، beautiful → more beautiful.',
        'questions': [('A giraffe is ____ than a zebra.', ['tall','taller','tallest'],'taller'), ('An elephant is ____ than a monkey.', ['bigger','biggest','big'],'bigger'), ('This bird is ____ beautiful than that one.', ['more','most','much'],'more'), ('A fox is ____ than an elephant.', ['smaller','smallest','small'],'smaller'), ('A lion is stronger ____ a cat.', ['then','than','that'],'than')]
    },
    'Unit 4 | Prepositions of Place': {
        'explain': 'حروف الجر تساعدنا على وصف مكان شيء بالنسبة لشيء آخر.',
        'rules': ['in = داخل: The book is in the bag.', 'on = على: The pen is on the desk.', 'behind = خلف: The tree is behind the school.', 'in front of = أمام: The bus is in front of the school.', 'next to = بجوار: The library is next to the school.', 'between = بين: The park is between two buildings.'],
        'tip': 'between تستخدم غالبًا عندما يكون الشيء بين شيئين.',
        'questions': [('The book is ____ the bag (inside).', ['in','on','behind'],'in'), ('The pen is ____ the table (on top).', ['between','on','in'],'on'), ('The tree is ____ the house (at its back).', ['behind','next to','on'],'behind'), ('The park is ____ two schools.', ['between','in','on'],'between'), ('The library is ____ the hospital (beside it).', ['next to','between','behind'],'next to')]
    },
    'Unit 5 | Superlative Adjectives': {
        'explain': 'نستخدم صيغة التفضيل للمقارنة بين ثلاثة أشياء أو أكثر. غالبًا نضع the + adjective-est أو the most + adjective.',
        'rules': ['Ali is the tallest boy.', 'This is the biggest building.', 'Mona is the smartest student.', 'This is the most beautiful place.'],
        'tip': 'big → biggest، smart → smartest، happy → happiest.',
        'questions': [('He is the ____ student in our class.', ['smart','smarter','smartest'],'smartest'), ('The blue pen is the ____.', ['longest','longer','long'],'longest'), ('This is the ____ house.', ['biggest','bigger','big'],'biggest'), ('She is the ____ girl in the group.', ['shortest','shorter','short'],'shortest'), ('This is the ____ interesting story.', ['more','most','much'],'most')]
    },
    'Unit 6 | Past Simple (Story Language)': {
        'explain': 'مراجعة مساعدة لفهم أفعال الماضي في قصة The Hundred Dresses. نستخدم الماضي البسيط لحدث انتهى. الأفعال المنتظمة غالبًا تأخذ ed، وبعض الأفعال تتغير تمامًا.',
        'rules': ['Wanda wore a blue dress. (wear → wore)', 'Miss Mason announced a competition. (announce → announced)', 'Wanda won the competition. (win → won)', 'They wrote a letter. (write → wrote)', 'She was absent. / They were sorry.'],
        'tip': 'هذه مراجعة لفهم لغة القصة، وليست ادعاءً بوجود صفحة جرامر مستقلة في الوحدة السادسة.',
        'questions': [('Wanda ____ a blue dress.', ['wear','wore','wears'],'wore'), ('Miss Mason ____ a competition.', ['announced','announce','announces'],'announced'), ('Wanda ____ the competition.', ['win','wins','won'],'won'), ('They ____ a letter.', ['wrote','write','writes'],'wrote'), ('She ____ absent.', ['was','were','are'],'was')]
    }
}

def show_grammar():
    st.header('📘 جرامر الصف الرابع | شرح وتدريبات')
    st.caption('مراجعة تفاعلية للقواعد المرتبطة بالوحدات؛ اعتمدنا على صفحات الكتاب المتاحة وموضوعات الوحدات التي شاركتِها.')
    choice=st.selectbox('📚 اختاري قاعدة الجرامر', list(LESSONS),key='grammar_choice')
    lesson=LESSONS[choice]
    st.subheader(choice)
    st.info(lesson['explain'])
    st.markdown('### ✨ أمثلة')
    for example in lesson['rules']: st.write('✅ '+example)
    st.warning('💡 '+lesson['tip'])
    st.markdown('### 🎯 اختبر نفسك')
    with st.form('grammar_quiz_'+str(list(LESSONS).index(choice))):
        selected=[]
        for i,(question,options,answer) in enumerate(lesson['questions'],1):
            selected.append(st.radio(f'{i}. {question}',options,index=None,key=f'gr_{list(LESSONS).index(choice)}_{i}'))
        submitted=st.form_submit_button('✅ صحح الاختبار',use_container_width=True)
    if submitted:
        if any(v is None for v in selected): st.warning('جاوب على كل الأسئلة الأول يا بطل!')
        else:
            score=sum(v==q[2] for v,q in zip(selected,lesson['questions']))
            st.success(f'🏆 درجتك: {score} من {len(selected)}')
            st.progress(score/len(selected))
            for i,(v,q) in enumerate(zip(selected,lesson['questions']),1):
                st.write(f"{'✅' if v==q[2] else '❌'} السؤال {i}: الإجابة الصحيحة **{q[2]}**")
            if score==len(selected): st.balloons()

def render(): show_grammar()
def main(): show_grammar()
if __name__ == '__main__':
    st.set_page_config(page_title='Grammar Grade 4',page_icon='📘')
    show_grammar()

