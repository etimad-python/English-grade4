# -*- coding: utf-8 -*-
"""Unit 6: The Hundred Dresses | Grade 4. Exercises based on user-provided textbook pages."""
import streamlit as st
VOCAB = [
('dress','فستان'),('closet','دولاب ملابس'),('playground','ملعب'),('competition','مسابقة'),('drawings','رسومات'),('medal','ميدالية'),('sign','يوقّع'),('letter','خطاب'),('announce','يعلن'),('winner','فائز'),('faded','باهت'),('popular','مشهور'),('annoying','مزعج'),('absent','غائب'),('notice','يلاحظ'),('behavior','سلوك'),('expensive','غالي الثمن'),('bullying','تنمّر'),('apologize','يعتذر')]
EVENTS = [
('Wanda wore the same faded blue dress.','كانت واندا ترتدي الفستان الأزرق الباهت نفسه.'),
('Peggy and other girls teased Wanda about her hundred dresses.','ضايقت بيجي وبعض الفتيات واندا بسبب حديثها عن مئة فستان.'),
('Miss Mason announced a drawing competition.','أعلنت المعلمة مسابقة للرسم.'),
('Wanda won with one hundred dress drawings, but she was absent.','فازت واندا بمئة رسمة لفساتين، لكنها كانت غائبة.'),
('Wanda’s family moved to a big city to escape unkindness.','انتقلت أسرة واندا إلى مدينة كبيرة هربًا من المعاملة السيئة.'),
('Peggy and Maddie sent Wanda an apology letter.','أرسلت بيجي ومادي خطاب اعتذار.'),
('Wanda replied kindly and offered them her drawings.','ردت واندا بلطف وطلبت منهما الاحتفاظ برسوماتها.'),
('Peggy and Maddie promised to speak up against bullying.','وعدت بيجي ومادي بالدفاع عن الآخرين ضد التنمر.')]
QUESTIONS = [
('Who wore a faded blue dress?', ['Wanda','Peggy','Maddie'], 'Wanda','واندا كانت ترتدي الفستان الأزرق.'),
('Where did the girls annoy Wanda?', ['Playground','Hospital','Museum'],'Playground','حدث ذلك في الملعب.'),
('Who announced the drawing competition?', ['Miss Mason','Wanda','Maddie'],'Miss Mason','المعلمة هي التي أعلنت المسابقة.'),
('What did Wanda win?', ['Drawing competition','Running race','Singing contest'],'Drawing competition','فازت بمسابقة الرسم.'),
('What did Wanda draw?', ['One hundred dresses','One hundred houses','Ten trees'],'One hundred dresses','رسمت مئة فستان.'),
('Why did Wanda’s family move?', ['To avoid unkindness','To win a medal','To buy a closet'],'To avoid unkindness','انتقلت الأسرة لتجنب الإساءة.'),
('Who wrote an apology letter?', ['Peggy and Maddie','Miss Mason','Wanda’s dad'],'Peggy and Maddie','كتبت بيجي ومادي اعتذارًا.'),
('What did Wanda want the girls to keep?', ['Her drawings','Her shoes','Her books'],'Her drawings','طلبت منهما الاحتفاظ برسوماتها.'),
('What is the moral of the story?', ['Do not judge by appearance','Laugh at others','Only expensive clothes matter'],'Do not judge by appearance','لا نحكم على الآخرين من مظهرهم.'),
('Wanda had one hundred real dresses.', ['True','False'],'False','الفساتين كانت رسومات.'),
('Wanda won the drawing competition.', ['True','False'],'True','فازت واندا بالمسابقة.'),
('Wanda’s mother wrote to Miss Mason.', ['True','False'],'False','الخطاب جاء من والد واندا.'),
('Who said they needed to apologize?', ['Maddie','Peggy','Miss Mason'],'Maddie','مادي اقترحت الاعتذار.'),
('Who said she would choose one boy and one girl?', ['Miss Mason','Wanda','Peggy'],'Miss Mason','المعلمة أعلنت ذلك.'),
('What is the right response to bullying?', ['Tell a trusted teacher','Laugh too','Ignore it'],'Tell a trusted teacher','اطلب المساعدة ودافع عن زميلك بأمان.')]

def test(items, key):
    with st.form(key):
        responses=[]
        for i,(q,choices,answer,reason) in enumerate(items):
            responses.append(st.radio(f'{i+1}. {q}',choices,index=None,key=f'{key}_{i}'))
        done=st.form_submit_button('✅ تصحيح الإجابات')
    if done:
        if any(v is None for v in responses): st.warning('جاوب على كل الأسئلة أولًا.'); return
        score=sum(v==q[2] for v,q in zip(responses,items))
        st.success(f'درجتك {score} من {len(items)}')
        st.progress(score/len(items))
        for i,(v,q) in enumerate(zip(responses,items),1): st.write(f"{'✅' if v==q[2] else '❌'} {i}: {q[2]} | {q[3]}")
        if score==len(items): st.balloons()

def render():
    st.title('📖 Unit 6 | The Hundred Dresses')
    st.caption('محتوى تعليمي مبني على الصفحات المصورة من كتاب المدرسة، مع أسئلة إضافية من إعدادنا.')
    a,b,c,d,e,f=st.tabs(['📚 Vocabulary','👧 Characters','📖 Story','🎯 Practice','✍️ Writing','🏆 Final Quiz'])
    with a:
        st.subheader('Story Vocabulary')
        i=st.select_slider('اختر بطاقة',options=list(range(1,len(VOCAB)+1)),key='u6_card')-1
        st.info(f'### {VOCAB[i][0]}  |  **{VOCAB[i][1]}**')
        with st.expander('جميع الكلمات'): st.table([{'English':x,'العربية':y} for x,y in VOCAB])
        test([('What does closet mean?',['دولاب ملابس','حديقة','خطاب'],'دولاب ملابس','closet = دولاب ملابس'),('What does apologize mean?',['يعتذر','يعلن','يرسم'],'يعتذر','apologize = يعتذر'),('What does medal mean?',['ميدالية','فستان','مسابقة'],'ميدالية','medal = ميدالية')],'u6_words')
    with b:
        for name,role in [('Wanda','الطالبة الموهوبة في الرسم'),('Peggy','زميلة ضايقت واندا ثم اعتذرت'),('Maddie','زميلة صمتت أولًا ثم اعتذرت'),('Miss Mason','المعلمة التي أعلنت المسابقة')]: st.info(f'**{name}**: {role}')
        st.markdown('**Setting:** The school | **Moral:** We shouldn’t judge others by their appearance.')
    with c:
        st.subheader('Story Events | شرح الأحداث')
        for i,(en,ar) in enumerate(EVENTS,1):
            with st.expander(f'{i}. {en}',expanded=i==1): st.write(ar)
        st.markdown('**Think:** Why is it important to speak up when someone is bullied?')
    with d:
        st.subheader('Story Comprehension & True / False')
        test(QUESTIONS[:9],'u6_comprehension')
        st.subheader('True / False & Characters')
        test(QUESTIONS[9:14],'u6_tf')
        st.subheader('Put the events in order')
        correct=['Wanda talks about her dresses','The girls tease Wanda','Wanda wins the drawing competition','Wanda moves away','Peggy and Maddie apologize']
        with st.form('u6_order'):
            chosen=[st.selectbox(f'Event {j+1}', ['Choose...']+correct,key=f'u6_order_{j}') for j in range(5)]
            go=st.form_submit_button('تحقق من الترتيب')
        if go:
            if 'Choose...' in chosen or len(set(chosen))<5: st.warning('اختر خمسة أحداث مختلفة.')
            else: st.success('✅ ترتيب صحيح!' if chosen==correct else '❌ راجع ترتيب القصة. الصحيح: '+' → '.join(correct))
        st.subheader('What would you do?')
        test(QUESTIONS[14:],'u6_values')
    with e:
        st.subheader('Write back as Wanda | اكتب خطاب رد')
        st.write('تخيل أنك واندا. اكتب ردًا لطيفًا إلى بيجي ومادي من 4 إلى 6 جمل.')
        st.info('Useful phrases: Dear Peggy and Maddie, / Thank you for your letter. / I am happy at my new school. / Please keep my drawings. / Best wishes, Wanda')
        txt=st.text_area('Your letter',height=180,key='u6_letter')
        if st.button('🔎 فحص مبدئي',key='u6_check'):
            if not txt.strip(): st.warning('اكتب الخطاب أولًا.')
            else:
                st.write(f'عدد الكلمات: {len(txt.split())}')
                st.write('✅ يوجد تحية' if 'dear' in txt.lower() else '💡 ابدأ بتحية Dear...')
                st.write('✅ يوجد ختام' if any(x in txt.lower() for x in ['wanda','best wishes','love,']) else '💡 أضف توقيعًا في النهاية.')
                st.caption('هذا فحص شكلي فقط، وليس تصحيحًا شاملًا للقواعد أو المعنى.')
    with f:
        test(QUESTIONS,'u6_final')

def show(): render()
def main(): render()
def app(): render()
if __name__=='__main__':
    st.set_page_config(page_title='Unit 6 - The Hundred Dresses',page_icon='📖')
    render()

