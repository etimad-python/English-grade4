# -*- coding: utf-8 -*-
"""Glossary of Words and Phrases: transcribed from visible textbook pages; Arabic translations added."""
import streamlit as st
GROUPS = {'Action Words': [('run', 'يجري'),
                  ('draw', 'يرسم'),
                  ('plant', 'يزرع'),
                  ('exercise', 'يمارس الرياضة'),
                  ('clean', 'ينظف'),
                  ('announce', 'يعلن')],
 'Animals': [('giraffe', 'زرافة'),
             ('elephant', 'فيل'),
             ('monkey', 'قرد'),
             ('zebra', 'حمار وحشي'),
             ('fox', 'ثعلب'),
             ('lion', 'أسد'),
             ('endangered', 'مهدد بالانقراض'),
             ('hunt', 'يصطاد')],
 'Community & Culture': [('neighbor', 'جار'),
                         ('trash', 'قمامة'),
                         ('trees', 'أشجار'),
                         ('street', 'شارع'),
                         ('factory', 'مصنع'),
                         ('flag', 'علم'),
                         ('tradition', 'تقليد'),
                         ('festival', 'مهرجان')],
 'Healthy Habits': [('vegetable', 'خضار'), ('exercise', 'رياضة'), ('sleep', 'نوم')],
 'Jobs': [('doctor', 'طبيب'),
          ('engineer', 'مهندس'),
          ('nurse', 'ممرضة'),
          ('teacher', 'معلم'),
          ('firefighter', 'رجل إطفاء'),
          ('police officer', 'ضابط شرطة'),
          ('carpenter', 'نجار'),
          ('wildlife photographer', 'مصور الحياة البرية'),
          ('voice-over actor', 'ممثل أداء صوتي')],
 'Numbers & Objects': [('hundred', 'مئة'),
                       ('billion', 'مليار'),
                       ('gift', 'هدية'),
                       ('uniform', 'زي موحد'),
                       ('furniture', 'أثاث')],
 'Phonics': [('plane', 'طائرة'),
             ('plate', 'طبق'),
             ('feed', 'يطعم'),
             ('home', 'منزل'),
             ('rope', 'حبل'),
             ('hat', 'قبعة'),
             ('pen', 'قلم'),
             ('pot', 'قدر'),
             ('bat', 'خفاش / مضرب'),
             ('pan', 'مقلاة')],
 'Places': [('school', 'مدرسة'),
            ('library', 'مكتبة'),
            ('hospital', 'مستشفى'),
            ('bazaar', 'سوق'),
            ('Siwa Oasis', 'واحة سيوة'),
            ('Cairo Tower', 'برج القاهرة'),
            ('pyramids', 'أهرامات')],
 'Prepositions': [('in', 'في'),
                  ('on', 'على'),
                  ('behind', 'خلف'),
                  ('in front of', 'أمام'),
                  ('next to', 'بجوار'),
                  ('between', 'بين')],
 'Story & Writing': [('setting', 'زمان ومكان القصة'),
                     ('characters', 'شخصيات'),
                     ('plot', 'أحداث القصة'),
                     ('first', 'أولًا'),
                     ('then', 'ثم'),
                     ('after that', 'بعد ذلك'),
                     ('finally', 'أخيرًا'),
                     ('sign', 'يوقّع'),
                     ('title', 'عنوان'),
                     ('date', 'تاريخ'),
                     ('writer’s name', 'اسم الكاتب'),
                     ('heading', 'عنوان رئيسي'),
                     ('sub-heading', 'عنوان فرعي'),
                     ('call to action', 'دعوة لاتخاذ إجراء')],
 'Tools & Visual Literacy': [('ladder', 'سلم'),
                             ('water hose', 'خرطوم مياه'),
                             ('tools', 'أدوات'),
                             ('blog', 'مدونة')]}

def render():
    st.title('📚 Glossary | قاموس الإنجليزي رابعة ابتدائي')
    st.caption('الكلمات الظاهرة في صفحات القاموس المرسلة فقط؛ لا يشمل الأجزاء المقطوعة من الصور.')
    category=st.selectbox('اختر مجموعة الكلمات',list(GROUPS))
    words=GROUPS[category]
    st.write(f'عدد الكلمات في المجموعة: {len(words)}')
    index=st.slider('بطاقة رقم',1,len(words),1,key='gloss_card')-1
    st.info(f'### {words[index][0]}\n**{words[index][1]}**')
    with st.expander('عرض المجموعة كاملة'):
        st.table([{'English':en,'العربية':ar} for en,ar in words])
    st.subheader('🎯 اختبر نفسك')
    with st.form('gloss_quiz_'+category.replace(' ','_')):
        responses=[]
        for i,(en,ar) in enumerate(words[:min(8,len(words))]):
            distractors=[x[1] for x in words if x[1]!=ar][:2]
            choices=sorted([ar]+distractors)
            responses.append(st.radio(f'{i+1}. معنى {en}؟',choices,index=None,key=f'g_{category}_{i}'))
        submitted=st.form_submit_button('✅ تصحيح')
    if submitted:
        if any(v is None for v in responses): st.warning('جاوب على كل الأسئلة.')
        else:
            score=sum(v==words[i][1] for i,v in enumerate(responses))
            st.success(f'درجتك: {score} / {len(responses)}')
            st.progress(score/len(responses))
            for i,v in enumerate(responses):
                if v!=words[i][1]: st.write(f'❌ {words[i][0]} = {words[i][1]}')
            if score==len(responses): st.balloons()

def show(): render()
def main(): render()
def app(): render()
if __name__=='__main__':
    st.set_page_config(page_title='Grade 4 Glossary',page_icon='📚')
    render()

