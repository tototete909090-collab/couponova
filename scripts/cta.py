import os

M = {
    'aliexpress': ('https://s.click.aliexpress.com/e/_c3xzgmmZ',
                   'https://rzekl.com/g/1e8d1144941988290c2416525dc3e8/?ulp=https%3A%2F%2Fwww.aliexpress.com%2F'),
    'alibaba': ('https://rzekl.com/g/pm1aev55cl1988290c24219aa26f6f/',
                'https://rzekl.com/g/pm1aev55cl1988290c24219aa26f6f/?ulp=https%3A%2F%2Fwww.alibaba.com%2F'),
    'hm': ('https://gndrz.com/g/hzlo6dpe2b1988290c241b24ab9504/',
           'https://gndrz.com/g/hzlo6dpe2b1988290c241b24ab9504/?ulp=https%3A%2F%2Fhm.com%2F'),
    'eyewa': ('https://dorinebeaumont.com/g/5brfq9vg0i1988290c24b7da7466f8/',
              'https://dorinebeaumont.com/g/5brfq9vg0i1988290c24b7da7466f8/?ulp=https%3A%2F%2Feyewa.com%2F'),
    'chicme': ('https://rzekl.com/g/gf807z8tar1988290c24312b8f391a/',
               'https://rzekl.com/g/gf807z8tar1988290c24312b8f391a/?ulp=https%3A%2F%2Fwww.chicme.com%2F'),
    'huawei-uae': ('https://ficca2021.com/g/2k0ixkhyho1988290c24fc61652cc0/',
                   'https://ficca2021.com/g/2k0ixkhyho1988290c24fc61652cc0/?ulp=https%3A%2F%2Fconsumer.huawei.com%2Fae-en%2Foffer%2F'),
    'canon-uae': ('https://dhwnh.com/g/nf984sc59w1988290c24697a6f5f74/',
                  'https://dhwnh.com/g/nf984sc59w1988290c24697a6f5f74/?ulp=https%3A%2F%2Fuaestore.canon-me.com%2F'),
    'reebok': ('https://ficca2021.com/g/c03arsuvru1988290c24f3199c6ed1/',
               'https://ficca2021.com/g/c03arsuvru1988290c24f3199c6ed1/?ulp=https%3A%2F%2Fwww.reebok.ae%2F'),
    'dkny': ('https://plrvq.com/g/o8vhdobxgs1988290c24414deb9469/',
             'https://plrvq.com/g/o8vhdobxgs1988290c24414deb9469/?ulp=https%3A%2F%2Fdkny.com.kw%2F'),
    'lg-saudi': ('https://zejcl.com/g/efmcw9mw1i1988290c24c31d685009/',
                 'https://zejcl.com/g/efmcw9mw1i1988290c24c31d685009/?ulp=https%3A%2F%2Fwww.lg.com%2F'),
}

for slug, (old, new) in M.items():
    for p in (slug + '/index.html', 'en/' + slug + '/index.html'):
        if not os.path.exists(p):
            print('MISSING', p)
            continue
        s = open(p, encoding='utf-8').read()
        c = s.count(old)
        if c:
            open(p, 'w', encoding='utf-8').write(s.replace(old, new))
        print('%s replaced=%d' % (p, c))
