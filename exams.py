# -*- coding: utf-8 -*-
"""Grade 4 English interactive exams. Original practice based on supplied curriculum topics."""
import random
import streamlit as st

# Each question: prompt, options, correct answer, explanation, skill
BANK = {
 'Unit 1 | The Five Senses': [
 ('We use our eyes to ____.',['see','hear','taste'],'see','Eyes help us see.','Vocabulary'),
 ('We use our ears to ____.',['smell','hear','touch'],'hear','Ears help us hear.','Vocabulary'),
 ('We use our nose to ____.',['smell','see','taste'],'smell','Nose helps us smell.','Vocabulary'),
 ('She ____ healthy food.',['eat','eats','eating'],'eats','She + eats.','Grammar'),
 ('I ____ exercise every day.',['do','does','doing'],'do','I + do.','Grammar'),
 ('He ____ to school.',['go','goes','going'],'goes','He + goes.','Grammar'),
 ('We ____ our hands.',['wash','washes','washing'],'wash','We + wash.','Grammar'),
 ('A healthy habit is ____.',['sleeping well','never sleeping','eating only sweets'],'sleeping well','Good sleep is healthy.','Vocabulary')],
 'Unit 2 | My Community': [
 ('A ____ lives near your home.',['neighbor','lion','doctor'],'neighbor','Neighbor = جار.','Vocabulary'),
 ('Put trash in the ____.',['bin','river','road'],'bin','Keep the community clean.','Vocabulary'),
 ('A ____ is a celebration.',['festival','factory','station'],'festival','Festival = مهرجان.','Vocabulary'),
 ('She ____ not litter.',['do','does','are'],'does','She + does not.','Grammar'),
 ('____ you help your community?',['Do','Does','Is'],'Do','Do + you.','Grammar'),
 ('Does he ____ the street?',['clean','cleans','cleaning'],'clean','After does use base verb.','Grammar'),
 ('They ____ not throw trash.',['do','does','is'],'do','They + do not.','Grammar'),
 ('A volunteer ____ people.',['helps','hurt','hurts'],'helps','A volunteer helps others.','Vocabulary')],
 'Unit 3 | Animals in Our World': [
 ('A giraffe has a long ____.',['neck','trunk','wing'],'neck','Giraffes have long necks.','Vocabulary'),
 ('An elephant has a ____.',['trunk','beak','fin'],'trunk','Elephant = trunk.','Vocabulary'),
 ('A zebra has ____.',['stripes','feathers','wings'],'stripes','Zebras have stripes.','Vocabulary'),
 ('An elephant is ____ than a fox.',['bigger','biggest','big'],'bigger','Comparative: bigger than.','Grammar'),
 ('A giraffe is ____ than a monkey.',['taller','tallest','tall'],'taller','Comparative: taller than.','Grammar'),
 ('This animal is ____ beautiful than that one.',['more','most','much'],'more','more beautiful than.','Grammar'),
 ('A fox is ____ than an elephant.',['smaller','smallest','small'],'smaller','Comparative: smaller.','Grammar'),
 ('Endangered means at risk of ____.',['disappearing','running','sleeping'],'disappearing','Endangered animals need protection.','Vocabulary')],
 'Unit 4 | Egypt, My Homeland': [
 ('The ____ are ancient Egyptian structures.',['pyramids','factories','hospitals'],'pyramids','Pyramids = أهرامات.','Vocabulary'),
 ('The Cairo ____ is a tall landmark.',['Tower','Bazaar','Oasis'],'Tower','Cairo Tower.','Vocabulary'),
 ('Siwa is an ____.',['oasis','office','airport'],'oasis','Siwa Oasis.','Vocabulary'),
 ('The book is ____ the bag (inside).',['in','on','behind'],'in','in = داخل.','Grammar'),
 ('The pen is ____ the desk (on top).',['on','in','between'],'on','on = على.','Grammar'),
 ('The tree is ____ the house (at its back).',['behind','on','in'],'behind','behind = خلف.','Grammar'),
 ('The park is ____ two buildings.',['between','next to','on'],'between','between = بين.','Grammar'),
 ('The school is ____ the library (beside it).',['next to','in','behind'],'next to','next to = بجوار.','Grammar')],
 'Unit 5 | A Day at Work': [
 ('A ____ helps sick people.',['doctor','carpenter','teacher'],'doctor','Doctor = طبيب.','Vocabulary'),
 ('A ____ puts out fires.',['firefighter','nurse','engineer'],'firefighter','Firefighter = رجل إطفاء.','Vocabulary'),
 ('A ____ works with wood.',['carpenter','doctor','pilot'],'carpenter','Carpenter = نجار.','Vocabulary'),
 ('He is the ____ student in class.',['smartest','smarter','smart'],'smartest','the + smartest.','Grammar'),
 ('This is the ____ building.',['biggest','bigger','big'],'biggest','big → biggest.','Grammar'),
 ('She has the ____ hair in the group.',['shortest','shorter','short'],'shortest','short → shortest.','Grammar'),
 ('This is the ____ beautiful picture.',['most','more','much'],'most','the most beautiful.','Grammar'),
 ('A ____ teaches lessons.',['teacher','nurse','engineer'],'teacher','Teacher = معلم.','Vocabulary')],
 'Unit 6 | The Hundred Dresses': [
 ('Wanda wore a faded blue ____.',['dress','medal','letter'],'dress','Wanda wore a blue dress.','Story'),
 ('Wanda said she had a hundred ____.',['dresses','medals','books'],'dresses','She talked about a hundred dresses.','Story'),
 ('The teacher was ____.',['Miss Mason','Peggy','Maddie'],'Miss Mason','Miss Mason was the teacher.','Story'),
 ('Wanda won the drawing ____.',['competition','race','game'],'competition','Wanda won the drawing competition.','Story'),
 ('Wanda made beautiful ____.',['drawings','songs','cakes'],'drawings','Her dresses were drawings.','Story'),
 ('Peggy and Maddie wrote an apology ____.',['letter','song','poster'],'letter','They apologized in a letter.','Story'),
 ('Wanda’s family ____ to the big city.',['moved','move','moves'],'moved','Past tense: moved.','Grammar'),
 ('Wanda ____ the competition.',['won','win','wins'],'won','Past of win is won.','Grammar'),
 ('They ____ to Wanda.',['wrote','write','writes'],'wrote','Past of write is wrote.','Grammar'),
 ('We should not judge others by their ____.',['appearance','medals','closets'],'appearance','The story teaches kindness.','Story')]
}

def _questions(mode, unit, count):
    if mode == 'اختبار وحدة': return BANK[unit][:]
    pool=[(u,q) for u,qs in BANK.items() for q in qs]
    if mode == 'مراجعة الجرامر': pool=[(u,q) for u,q in pool if q[4]=='Grammar']
    rng=random.Random(2027)
    rng.shuffle(pool)
    return [q for u,q in pool[:count]]

def show_exam():
    st.header('📝 بنك الاختبارات | English Grade 4')
    st.caption('أسئلة تدريبية أصلية مرتبطة بموضوعات المنهج والصور التي شاركتِها؛ ليست نموذج امتحان وزاري رسميًا.')
    mode=st.selectbox('نوع الاختبار',['اختبار وحدة','مراجعة الجرامر','امتحان شامل'],key='exam_mode')
    unit=st.selectbox('اختاري الوحدة',list(BANK),key='exam_unit') if mode=='اختبار وحدة' else None
    count=st.select_slider('عدد الأسئلة',options=[10,15,20,25,30],value=20,key='exam_count') if mode!='اختبار وحدة' else None
    items=_questions(mode,unit,count)
    test_id=f'{mode}:{unit}:{count}'
    if st.session_state.get('exam_active_id')!=test_id:
        st.session_state.exam_active_id=test_id
        st.session_state.exam_attempt=st.session_state.get('exam_attempt',0)+1
    attempt=st.session_state.exam_attempt
    st.info(f'🎯 {len(items)} سؤال | درجة واحدة لكل سؤال | تصحيح فوري بعد التسليم')
    with st.form(f'exam_form_{attempt}'):
        responses=[]
        for i,(question,options,correct,explanation,skill) in enumerate(items,1):
            responses.append(st.radio(f'{i}. {question}',options,index=None,key=f'ex_{attempt}_{i}'))
        submitted=st.form_submit_button('✅ إنهاء الاختبار وعرض النتيجة',use_container_width=True)
    if submitted:
        if any(a is None for a in responses):
            st.warning('جاوب على كل الأسئلة قبل التسليم.')
        else:
            score=sum(a==q[2] for a,q in zip(responses,items))
            pct=round(100*score/len(items))
            st.success(f'🏆 نتيجتك: {score}/{len(items)} ({pct}%)')
            st.progress(score/len(items))
            if pct==100: st.balloons()
            elif pct>=75: st.info('👏 ممتاز! راجع الأسئلة التي أخطأت فيها.')
            else: st.info('💪 حاول مرة أخرى بعد مراجعة الكلمات والجرامر.')
            for i,(answer,q) in enumerate(zip(responses,items),1):
                status='✅' if answer==q[2] else '❌'
                st.write(f'{status} **{i}.** {q[0]}  |  **الإجابة:** {q[2]}  |  {q[3]}')
            st.caption('النتيجة تظهر هنا فقط ولا تُحفظ في حساب الطالب.')
    if st.button('🔄 محاولة جديدة',key='exam_retry'):
        st.session_state.exam_attempt+=1
        st.rerun()

def render(): show_exam()
def main(): show_exam()
if __name__=='__main__':
    st.set_page_config(page_title='English Grade 4 Exams',page_icon='📝')
    show_exam()

