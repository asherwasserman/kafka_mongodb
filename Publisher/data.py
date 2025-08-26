from sklearn.datasets import fetch_20newsgroups
import random

interesting_cats=['alt.atheism',
 'comp.graphics',
 'comp.os.ms-windows.misc',
 'comp.sys.ibm.pc.hardware',
 'comp.sys.mac.hardware',
 'comp.windows.x',
 'misc.forsale',
 'rec.autos',
 'rec.motorcycles',
 'rec.sport.baseball']

not_interesting_cats=['rec.sport.hockey',
 'sci.crypt',
 'sci.electronics',
 'sci.med',
 'sci.space',
 'soc.religion.christian',
 'talk.politics.guns',
 'talk.politics.mideast',
 'talk.politics.misc',
 'talk.religion.misc']

newsgroups_interesting=fetch_20newsgroups(subset='all',categories=interesting_cats)
newsgroups_not_interesting=fetch_20newsgroups(subset='all',categories=not_interesting_cats)


random_interesting = random.randint(0, (len(newsgroups_interesting.data)-10))
random_not_interesting = random.randint(0, (len(newsgroups_not_interesting.data)-10))
interesting = newsgroups_interesting.data[random_interesting:random_interesting+10]
not_interesting = newsgroups_not_interesting.data[random_interesting:random_interesting+10]
both = interesting + not_interesting
# class random_texts:
#     def __init__(self, category1=None, category2=None):
#         if category2 is None:
#             category2 = newsgroups_not_interesting
#         if category1 is None:
#             category1 = newsgroups_interesting
#         self.new_groups_interesting = category1
#         self.new_groups_not_interesting = category2
#
#     def get_20_random(self):
#         random_interesting = random.randint(0, (len(self.newsgroups_interesting.data)-10))
#         random_not_interesting = random.randint(0, (len(self.newsgroups_not_interesting.data)-10))
#         return newsgroups_interesting.data[random_interesting:random_interesting+10]
