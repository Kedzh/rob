import codecs
f = r'C:\Users\WORK_PC\Documents\Проекты\Обучение\робот-уборщик.html'
with codecs.open(f, 'r', 'utf-8') as fh:
    c = fh.read()
i1 = c.find('\nwall: `')
i2 = c.find('\nfloyd:')
if i1 >= 0 and i2 >= 0:
    c = c[:i1] + c[i2:]
    with codecs.open(f, 'w', 'utf-8') as fh:
        fh.write(c)
    print('Done')
else:
    print(f'i1={i1} i2={i2}')
