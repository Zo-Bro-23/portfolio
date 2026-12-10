import os

file = open('./_config.yml', 'r')
str = file.read()
file = open('./_config.yml', 'w')

str = str.replace('theme: moonwalk', '# theme: moonwalk')
str = str.replace('# remote_theme: abhinavs/moonwalk', 'remote_theme: abhinavs/moonwalk@f1491c81fb60b13d79734d15eb798139928d1baf')

file.write(str)
file.close()
