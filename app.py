# -*- coding: utf-8 -*-
import importlib
import streamlit as st

st.set_page_config(page_title='منصة الأستاذة اعتماد السيد أحمد متولي', page_icon='🇬🇧', layout='wide')
st.markdown('<style>.stApp{background:#f4f9ff;color:#172b4d}h1,h2,h3{color:#172b4d!important}</style>', unsafe_allow_html=True)
UNITS=['Unit 1: The Five Senses','Unit 2: My Community','Unit 3: Animals in Our World','Unit 4: Egypt, My Homeland','Unit 5: A Day at Work','Unit 6: The Hundred Dresses']

def load(name):
    try: return importlib.import_module(name)
    except ModuleNotFoundError as exc:
        st.error(f'ملف أو مكتبة غير موجودة أثناء تحميل {name}: {exc.name}')
    except Exception as exc:
        st.error(f'تعذر تحميل {name}: {type(exc).__name__}: {exc}')
    return None

def call(name,functions):
    mod=load(name)
    if mod is None: return
    for func in functions:
        fn=getattr(mod,func,None)
        if callable(fn):
            try: fn()
            except Exception as exc: st.error(f'خطأ أثناء عرض {name}: {type(exc).__name__}: {exc}')
            return
    st.warning(f'ملف {name}.py لا يحتوي على دالة عرض معروفة.')

def questions(items,prefix):
    for i,q in enumerate(items):
        ans=st.radio(q['q'],q['options'],index=None,key=f'{prefix}_q{i}')
        if st.button('✅ تصحيح',key=f'{prefix}_b{i}'):
            if ans is None: st.warning('اختار إجابة أولًا.')
            elif ans==q['answer']: st.success('🎈 ممتاز!')
            else: st.error('حاول مرة أخرى 💪'); st.info(f"الصحيح: {q['answer']} | {q.get('note','')}")

def show_data(data,prefix):
    st.header(data.get('title','English Lesson'))
    if data.get('summary'): st.info(data['summary'])
    for line in data.get('teaching',[]): st.write(line)
    for w in data.get('words',[]): st.markdown(f"**{w.get('en','')}** : {w.get('ar','')}")
    questions(data.get('questions',[]),prefix)

def show_unit1():
    mod=load('unit_01')
    if mod is None: return
    if isinstance(getattr(mod,'UNIT',None),dict): show_data(mod.UNIT,'u1')
    else: call('unit_01',['render_unit1','render','show'])

def show_unit2():
    mod=load('unit_02')
    if mod is None: return
    lessons=getattr(mod,'LESSONS',None)
    if isinstance(lessons,(list,tuple)) and lessons:
        st.header(getattr(mod,'UNIT_2_TITLE',UNITS[1]))
        labels=[lesson.get('title',f'Lesson {i+1}') for i,lesson in enumerate(lessons)]
        idx=st.selectbox('اختار الدرس',range(len(labels)),format_func=lambda i:labels[i],key='unit2_lesson')
        show_data(lessons[idx],f'u2_{idx}')
        st.text_area('✍️ تدريب الكتابة',key=f'u2_write_{idx}')
    else: call('unit_02',['render_unit2','render','show'])

def show_unit5():
    mod=load('unit_05')
    if mod is None: return
    for name in ['render_unit5','render_unit_05','render','show','main','app']:
        fn=getattr(mod,name,None)
        if callable(fn):
            try: fn()
            except Exception as exc: st.error(f'خطأ في الوحدة الخامسة: {type(exc).__name__}: {exc}')
            return
    if isinstance(getattr(mod,'UNIT',None),dict): show_data(mod.UNIT,'u5'); return
    lessons=getattr(mod,'LESSONS',None)
    if isinstance(lessons,(list,tuple)) and lessons:
        st.header(getattr(mod,'UNIT_5_TITLE',UNITS[4]))
        labels=[x.get('title',f'Lesson {i+1}') for i,x in enumerate(lessons)]
        idx=st.selectbox('اختار الدرس',range(len(labels)),format_func=lambda i:labels[i],key='unit5_lesson')
        show_data(lessons[idx],f'u5_{idx}')
        return
    st.warning('طريقة عرض unit_05.py غير معروفة؛ نحتاج مراجعة محتواه.')

def main():
    st.title('🇬🇧 منصة الأستاذة اعتماد السيد أحمد متولي')
    st.caption('الصف الرابع الابتدائي | اللغة الإنجليزية | الترم الأول 2026/2027')
    st.info('📞 الاشتراك والمحفظة: 01227125491 | نسخة تعليمية قيد الإعداد')
    call('subscriptions',['sidebar'])
    tabs=st.tabs(['📚 الوحدات','📘 الجرامر','📝 الاختبارات','✍️ البراجراف','📸 المصحح الذكي','📗 القاموس'])
    with tabs[0]:
        index=st.selectbox('اختار الوحدة',range(6),format_func=lambda i:UNITS[i],key='main_unit')
        if index==0: show_unit1()
        elif index==1: show_unit2()
        elif index==2: call('unit_03',['render_unit3','render_unit_03','render','show'])
        elif index==3: call('unit_04',['render_unit4','render_unit_04','render','show'])
        elif index==4: show_unit5()
        else: call('unit_06',['render_unit6','render','show','main'])
    with tabs[1]: call('grammar',['show_grammar','render'])
    with tabs[2]: call('exams',['show_exam','render'])
    with tabs[3]: call('paragraph',['show_paragraph','render'])
    with tabs[4]: call('ai_corrector',['show_corrector','render'])
    with tabs[5]: call('glossary',['render','show','main'])
    st.caption('🌟 المحتوى التعليمي قيد المراجعة قبل إتاحته للطلاب.')

if __name__=='__main__': main()

