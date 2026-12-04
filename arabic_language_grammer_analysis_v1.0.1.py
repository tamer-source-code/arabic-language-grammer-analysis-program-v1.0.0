verb = ""
an = ""
while True:
    iv = False
    u = input("اكتب الجملة: "[::-1])
    print(u[::-1])
    t = input("اكتب الكلمة: "[::-1])
    print(t[::-1])
    dd = list(t)
    x = ""
    print(hex(id(x)))
    words = u.split()
    for word in words:
        if word == "":
            continue
        if words.index(word)+1 >= len(words):
            words.append("")
        if len(words) == 2:
            if words[0] == word:
                if next((word.removesuffix(s) for s in ["نا","وه","ني","ي","كَ","كِ","كما","كم","كن","هُ","ها","هما","هم","هن","تُما","تُنَّ","تُم","تَ","تِ","تُ","تْ","ت","نَ","نا","وا","ُوا","َا"] if word.endswith(s)), word).endswith("َ"):
                    iv = True
                    verb = word
                    if word.endswith(("تْ","َا")) or not word.endswith(("تُما","تُنَّ","تُم","تَ","تِ","تُ","ت","نَ","نا","َا")):
                        x += ".فعل ماضي مبني بالفتح"
                    elif  word.endswith(("وا","ُوا")):
                        x += ".فعل ماضي مبني بالضم"
                    if word.endswith(("تُما","تُنَّ","تُم","تَ","تِ","تُ","ت","نَ","نا")):
                        x += ".فعل ماضي مبني بالسكون"
                elif (word.startswith(("لأ","لت","لن","لي")) and word.endswith("َ")) or (word.startswith(("سن","ست","سي","سأ","أ","ن","ت","ي")) and word.endswith(("ون","ين","ان","نا","وه","ني","كَ","كِ","كما","كم","كن","هُ","ها","هما","هم","هن","تُما","تُنَّ","تُم","تَ","تِ","تُ","تْ","ت","نَ","نا",))) or (word.startswith(("سن","ست","سي","سأ","أ","ي","ت","ن")) and word.endswith("ُ")):
                    iv = True
                    verb = word
                    if word.startswith(("لأ","لت","لن","لي")) and not word.endswith("ون"):
                        x += ".فعل مضارع منصوب وعلامة نصبه الفتحة"
                    elif word.endswith(("ون","ان","ين")):
                        x += ".فعل مضارع مرفوع، وعلامة رفعه ثبوت النون"
                    elif word.endswith("نَ"):
                        x += ".فعل مضارع مبني على السكون"
                    else:
                        x += ".فعل مضارع مرفوع، وعلامة رفعه الضمة"
                else:
                    if word.endswith("ان"):
                        x += ".مبتدأ مرفوع وعلامة رفعه الألف لأنه مثنى"
                    elif word.endswith("ون"):
                         x += ".مبتدأ مرفوع وعلامة رفعه الواو لأنه جمع مذكر سالم"
                    elif word.endswith("ات"):
                        x += ".مبتدأ مرفوع وعلامة رفعه الضمة لأنه جمع مؤنث سالم"
                    elif word in ["أنا", "نحن","أنت", "أنتما", "أنتم", "أنتن","هو", "هي", "هما", "هم", "هن"]:
                        x += ".ضمير منفصل مبني في محل رفع مبتدأ"
                    else:
                        x += ".مبتدأ مرفوع وعلامة رفعه الضمة لأنه مفرد أو جمع تكسير" 
            if words[1] == word:
                if iv:
                    if words[words.index(word)-1].endswith(("تُما","تُنَّ","تُم","تَ","تِ","تُ","ت","نَ","نا","َا","ون","ان")):
                        if word.endswith("ينِ"):
                            x += ".مفعول به منصوب و علمة نصبه الياء لانه مثنى"
                        elif word.endswith("ينَ"):
                            x += ".مفعول به منصوب و علمة نصبه الياء لانه جمع مذكر سالم"
                        elif word.endswith("اتَ"):
                            x += ".مفعول به منصوب وعلامة نصبه الكسرة لأنه جمع مؤنث سالم"
                        else:
                            x += ".مفعول به منصوب و علمة نصبه الفتحة لانه مفرد أو جمع تكسير"
                    else:
                        if word.endswith("ان"):
                                                x += ".فاعل مرفوع وعلامة رفعه الألف لأنه مثنى"
                        elif word.endswith("ون"):
                                                x += ".فاعل مرفوع وعلامة رفعه الواو لأنه جمع مذكر سالم"
                        elif word.endswith("ُات"):
                                                x += ".فاعل مرفوع وعلامة رفعه الضمة لأنه جمع مؤنث سالم"
                        else:
                                                x += ".فاعل مرفوع وعلامة رفعه الضمة لأنه مفرد أو جمع تكسير"
                
                else:
                  if word.endswith("ان"):
                                          x += ".خبر مرفوع وعلامة رفعه الألف لأنه مثنى"
                  elif word.endswith("ون"):
                                           x += ".خبر مرفوع وعلامة رفعه الواو لأنه جمع مذكر سالم"
                  elif word.endswith("ات"):
                                          x += ".خبر مرفوع وعلامة رفعه الضمة لأنه جمع مؤنث سالم"
                  elif word in ["أنا", "نحن","أنت", "أنتما", "أنتم", "أنتن","هو", "هي", "هما", "هم", "هن"]:
                                          x += ".ضمير منفصل مبني في محل رفع خبر"
                  else:
                                          x += ".خبر مرفوع وعلامة رفعه الضمة لأنه مفرد أو جمع تكسير"
        else:
            if words[words.index(word)] in ["من", "الى", "عن", "على", "في"]:
                    x += ".حرف جر لا محل له بالاعراب"
            if words[words.index(word)] in ["أن", "لن", "كي", "حتى"]:
                x += ".اداة نصب لا محل له بالاعراب"
            if words[words.index(word)] in ["لم","لما"]:
                x += ".اداة جزم لا محل لها بالاعراب"
            if words[words.index(word)] in ["و","ثم","أو"]:
                x += ".حرف عطف لا محل له بالاعراب"
            if words[words.index(word)] in ["إنَّ","أن","كأن","لكن","ليت","لعل"]:
                an = word
                x += ".حرف توكيد لا محل له من الإعراب"
            elif ((words[words.index(word)-1] in ["من", "الى", "عن", "على", "في"]) or word.startswith("بال") or word.startswith("كال") or word.startswith("لل"))and not words[0] == word :
                    if word.endswith("ينِ"):
                        x += ".اسم مجرور مجرور وعلامة جره الياء لأنه مثنى "
                    elif word.endswith("ينَ"):
                        x += ".اسم مجرور مجرور وعلامة جره الياء لأنه جمع مذكر سالم"
                    elif word.endswith("ات"):
                        x += ".اسم مجرور مجرور وعلامة جره الكسرة لأنه جمع مؤنث سالم"
                    elif word in ["أبيك", "أخيك", "حميك", "فيك", "ذي"]:
                        x += "اسم مجرور مجرور وعلامة رفعه الواو لأنه من الاسماء الخمسة"
                    else:
                        x += ".اسم مجرور مجرور وعلامة جره الكسرة لأنه مفرد أو جمع تكسير"
            if words[0] == word:
                            if next((word.removesuffix(s) for s in ["نا","وه","ني","ي","كَ","كِ","كما","كم","كن","هُ","ها","هما","هم","هن","تُما","تُنَّ","تُم","تَ","تِ","تُ","تْ","ت","نَ","نا","وا","ُوا","ا"] if word.endswith(s)), word).endswith("َ") or word.endswith("َ"):
                                verb = word
                                iv = True
                                if word.endswith(("تْ","َا")) or not word.endswith(("تُما","تُنَّ","تُم","تَ","تِ","تُ","ت","نَ","نا","َا")) or word in ["كانَ","أصبحَ","أضحىَ","أمسىَ","باتَ","ظلَ","صارَ","ليسَ"]:
                                    x += ".فعل ماضي مبني بالفتح"
                                elif  word.endswith(("وا","ُوا")):
                                    x += ".فعل ماضي مبني بالضم"
                                if word.endswith(("تُما","تُنَّ","تُم","تَ","تِ","تُ","ت","نَ","نا")) and not word in ["كانَ","أصبحَ","أضحىَ","أمسىَ","باتَ","ظلَ","صارَ","ليسَ"]:
                                    x += ".فعل ماضي مبني بالسكون"
                            elif (word.startswith(("لأ","لت","لن","لي"))  and word.endswith("َ")) or (word.startswith(("سن","ست","سي","سأ","أ","ن","ت","ي")) and word.endswith(("ون","ين","ان","نا","وه","ني","كَ","كِ","كما","كم","كن","هُ","ها","هما","هم","هن","تُما","تُنَّ","تُم","تَ","تِ","تُ","تْ","ت","نَ","نا",))) or (word.startswith(("سن","ست","سي","سأ","أ","ي","ت","ن")) and word.endswith("ُ")):
                                iv = True
                                verb = word
                                if word.startswith(("لأ","لت","لن","لي")) and not word.endswith("ون"):
                                    x += ".فعل مضارع منصوب وعلامة نصبه الفتحة"
                                elif word.endswith(("ون","ان","ين")):
                                    x += ".فعل مضارع مرفوع، وعلامة رفعه ثبوت النون"
                                elif word.endswith("نَ"):
                                    x += ".فعل مضارع مبني على السكون"
                                else:
                                    x += ".فعل مضارع مرفوع، وعلامة رفعه الضمة"
                            else:
                                if word.endswith("ان"):
                                    x += ".مبتدأ مرفوع وعلامة رفعه الألف لأنه مثنى"
                                elif word.endswith("ون"):
                                     x += ".مبتدأ مرفوع وعلامة رفعه الواو لأنه جمع مذكر سالم"
                                elif word.endswith("ات"):
                                    x += ".مبتدأ مرفوع وعلامة رفعه الضمة لأنه جمع مؤنث سالم"
                                elif word in ["أنا", "نحن","أنت", "أنتما", "أنتم", "أنتن","هو", "هي", "هما", "هم", "هن"]:
                                    x += ".ضمير منفصل مبني في محل رفع مبتدأ"
                                elif word in ["أبوك", "أخوك", "حموك", "فوك", "ذو"]:
                                    x += "مبتدا مرفوع وعلامة رفعه الواو لأنه من الاسماء الخمسة"
                                else:
                                    x += ".مبتدأ مرفوع وعلامة رفعه الضمة لأنه مفرد أو جمع تكسير"
            else: 
                if iv:
                                    if words[words.index(word)-1] in ["و","ثم","أو"] and not words[0] == word and not (words[words.index(word)-2] == verb and word.endswith(("ًا","ةً"))):
                                                        print(word)   
                                                        if word.endswith(("ُ","ان","ون")):
                                                                if word.endswith("ان"):
                                                                                                    x += ".اسم معطوف مرفوع وعلامة رفعه الألف لأنه مثنى "
                                                                elif word.endswith("ون"):
                                                                                                     x += ".اسم معطوف مرفوع وعلامة رفعه الواو لأنه جمع مذكر سالم"
                                                                elif word.endswith("ات"):
                                                                                                    x += ".اسم معطوف مرفوع وعلامة رفعه الضمة لأنه جمع مؤنث سالم"
                                                                elif word in ["أنا", "نحن","أنت", "أنتما", "أنتم", "أنتن","هو", "هي", "هما", "هم", "هن"]:
                                                                                                    x += ".ضمير منفصل مبني في محل رفع اسم معطوف"
                                                                elif word in ["أبوك", "أخوك", "حموك", "فوك", "ذو"]:
                                                                                                    x += "اسم معطوف مرفوع وعلامة رفعه الواو لأنه من الاسماء الخمسة"
                                                                else:
                                                                                                    x += ".اسم معطوف مرفوع وعلامة رفعه الضمة لأنه مفرد أو جمع تكسير"
                                                        elif word.endswith(("اتِ","ينَ","ينِ","َ","ًا","اتِ")) and not (words[words.index(word)-3] in ["من", "الى", "عن", "على", "في"] or words[words.index(word)-3].startswith(("كال","لل","بال"))):
                                                                if word.endswith("ينِ"):
                                                                                                                x +=  ".اسم معطوف منصوب و علمة نصبه الياء لانه مثنى"
                                                                elif word.endswith("ينَ"):
                                                                                                                x += ".اسم معطوف منصوب و علمة نصبه الياء لانه جمع مذكر سالم"
                                                                elif word.endswith("ِات"):
                                                                                                                x += ".اسم معطوف منصوب وعلامة نصبه الكسرة لأنه جمع مؤنث سالم"
                                                                elif word in ["أباك", "أخاك", "حماك", "فاك", "ذا"]:
                                                                                                                x += ".اسم معطوف منصوب وعلامة رفعه الياء لأنه من الاسماء الخمسة"
                                                                else:
                                                                                                                x += ".اسم معطوف منصوب و علمة نصبه الفتحة لانه مفرد أو جمع تكسير"
                                                        elif (words[words.index(word)-3] in ["من", "الى", "عن", "على", "في"] or words[words.index(word)-3].startswith(("كال","لل","بال"))) or (word.endswith("ِ")):
                                                                if word.endswith("ينِ"):
                                                                                        x += ".اسم معطوف مجرور وعلامة جره الياء لأنه مثنى "
                                                                elif word.endswith("ينَ"):
                                                                                        x += ".اسم معطوف مجرور وعلامة جره الياء لأنه جمع مذكر سالم"
                                                                elif word.endswith("ات"):
                                                                                        x += ".اسم معطوف مجرور وعلامة جره الكسرة لأنه جمع مؤنث سالم"
                                                                elif word in ["أبيك", "أخيك", "حميك", "فيك", "ذي"]:
                                                                                        x += "اسم معطوف مجرور وعلامة رفعه الواو لأنه من الاسماء الخمسة"
                                                                else:
                                                                                        x += ".اسم معطوف مجرور وعلامة جره الكسرة لأنه مفرد أو جمع تكسير"
                                    elif (((words[words.index(word)-1].endswith(("ي","كَ","كِ","كما","كم","كن","هُ","ها","هما","هم","هن")) or words[words.index(word)-1].endswith(("ينَ","ينَ","َ","ا","ين","اك","ذا","اتِ")) or words[words.index(word)+1].endswith(("ين","ينَ","ينَ","َ","ا","اك","ذا","ِات"))) and not word.endswith(("ين","ينَ","ينَ","َ","ا","ًا","اك","ذا","اتِ"))) and not word in ["من", "الى", "عن", "على", "في"]) and not  words[words.index(word)-2].endswith(("ون","ان","ُ","وك","ذو")):
                                        if words[words.index(word)-1].endswith(("تُما","تُنَّ","تُم","تَ","تِ","تُ","ت","نَ","نا","َا","ون","ان")) and next((word.removesuffix(s) for s in ["نا","وه","ني","ي","كَ","كِ","كما","كم","كن","هُ","ها","هما","هم","هن","تُما","تُنَّ","تُم","تَ","تِ","تُ","تْ","ت","نَ","نا","وا","ُوا","ا"] if word.endswith(s)), word).endswith("َ"):
                                            if word.endswith("ان"):
                                                                x += ".بدل مرفوع وعلامة رفعه الألف لأنه مثنى"
                                            elif word.endswith("ون"):
                                                                x += ".بدل مرفوع وعلامة رفعه الواو لأنه جمع مذكر سالم"
                                            elif word.endswith("اتُ"):
                                                                x += ".بدل مرفوع وعلامة رفعه الضمة لأنه جمع مؤنث سالم"
                                            elif word in ["أنا", "نحن","أنت", "أنتما", "أنتم", "أنتن","هو", "هي", "هما", "هم", "هن"]:
                                                                x += ".ضمير منفصل مبني في محل رفع بدل"
                                            elif word in ["أبوك", "أخوك", "حموك", "فوك", "ذو"]:
                                                                x += ".بدل مرفوع وعلامة رفعه الواو لأنه من الاسماء الخمسة"
                                            else:
                                                                x += ".بدل مرفوع وعلامة رفعه الضمة لأنه مفرد أو جمع تكسير"
                                        else:
                                            if verb in ["كانَ","أصبحَ","أضحىَ","أمسىَ","باتَ","ظلَ","صارَ","ليسَ"]:
                                                if word.endswith("ان"):
                                                                x += f".اسم {verb} مرفوع وعلامة رفعه الألف لأنه مثنى"
                                                elif word.endswith("ون"):
                                                                x += f".اسم {verb} مرفوع وعلامة رفعه الواو لأنه جمع مذكر سالم"
                                                elif word.endswith("اتُ"):
                                                                x += f".اسم {verb} مرفوع وعلامة رفعه الضمة لأنه جمع مؤنث سالم"
                                                elif word in ["أنا", "نحن","أنت", "أنتما", "أنتم", "أنتن","هو", "هي", "هما", "هم", "هن"]:
                                                                x += f".ضمير منفصل مبني في محل رفع اسم {verb}"
                                                elif word in ["أبوك", "أخوك", "حموك", "فوك", "ذو"]:
                                                                x += f".اسم {verb} مرفوع وعلامة رفعه الواو لأنه من الاسماء الخمسة"
                                                else:
                                                                x += f".اسم {verb} مرفوع وعلامة رفعه الضمة لأنه مفرد أو جمع تكسير"
                                            else:
                                                if word.endswith("ان"):
                                                                x += ".فاعل مرفوع وعلامة رفعه الألف لأنه مثنى"
                                                elif word.endswith("ون"):
                                                                x += ".فاعل مرفوع وعلامة رفعه الواو لأنه جمع مذكر سالم"
                                                elif word.endswith("اتُ"):
                                                                x += ".فاعل مرفوع وعلامة رفعه الضمة لأنه جمع مؤنث سالم"
                                                elif word in ["أنا", "نحن","أنت", "أنتما", "أنتم", "أنتن","هو", "هي", "هما", "هم", "هن"]:
                                                                x += ".ضمير منفصل مبني في محل رفع فاعل"
                                                elif word in ["أبوك", "أخوك", "حموك", "فوك", "ذو"]:
                                                                x += ".فاعل مرفوع وعلامة رفعه الواو لأنه من الاسماء الخمسة"
                                                else:
                                                                x += ".فاعل مرفوع وعلامة رفعه الضمة لأنه مفرد أو جمع تكسير"
                                    elif (((words[words.index(word)-1].endswith(("تُما","تُنَّ","تُم","تَ","تِ","تُ","ت","نَ","نا","َا","ون","ان")) or words[words.index(word)-1].endswith(("ون","ان","ُ","وك","ذو")) or words[words.index(word)+1].endswith(("ون","ان","ُ","وك","ذو"))) and not (sum(1 for char in verb if char in word.removesuffix("ًا")) / len(word.removesuffix("ًة").removesuffix("ًا")) * 100 > 50)) and not word in ["من", "الى", "عن", "على", "في","و","ثم","او","أو"]) and not  word in  ["صباحًا","مساءً","ليلًا","فجرًا","ظهرًا","عصرًا","مغربًا","عشاءً","صيفًا","شتاءً","ربيعًا","خريفًا","نهارًا","ليلًا","َفوق","تحتَ","يمينًا","يسارًا","أمامًا","خلفًا","يمينَ","يسارَ","أمامَ","خلفَ"]:
                                        print(word)
                                        if words[words.index(word)-1].endswith(("ي","كَ","كِ","كما","كم","كن","هُ","ها","هما","هم","هن")):
                                                if word.endswith("ينِ"):
                                                                                                x += ".بدل منصوب و علمة نصبه الياء لانه مثنى"
                                                elif word.endswith("ينَ"):
                                                                                                x += ".بدل منصوب و علمة نصبه الياء لانه جمع مذكر سالم"
                                                elif word.endswith("ِات"):
                                                                                                x += ".بدل منصوب وعلامة نصبه الكسرة لأنه جمع مؤنث سالم"
                                                elif word in ["أباك", "أخاك", "حماك", "فاك", "ذا"]:
                                                                                                x += ".بدل منصوب وعلامة رفعه الياء لأنه من الاسماء الخمسة"
                                                else:
                                                                                                x += ".بدل منصوب و علمة نصبه الفتحة لانه مفرد أو جمع تكسير"
                                        else:
                                            if verb in ["كانَ","أصبحَ","أضحىَ","أمسىَ","باتَ","ظلَ","صارَ","ليسَ"]:
                                                if word.endswith("ينِ"):
                                                    x += f".خبر {verb} منصوب و علمة نصبه الياء لانه مثنى"
                                                elif word.endswith("ينَ"):
                                                    x += f".خبر {verb} منصوب و علمة نصبه الياء لانه جمع مذكر سالم"
                                                elif word.endswith("اتِ"):
                                                    x += f".خبر {verb} منصوب وعلامة نصبه الكسرة لأنه جمع مؤنث سالم"
                                                elif word in ["أباك", "أخاك", "حماك", "فاك", "ذا"]:
                                                    x += f".خبر {verb} منصوب وعلامة رفعه الياء لأنه من الاسماء الخمسة"
                                                else:
                                                    x += f".خبر {verb} منصوب و علمة نصبه الفتحة لانه مفرد أو جمع تكسير"

                                            else:
                                                if word.endswith("ينِ"):
                                                    x += ".مفعول به منصوب و علمة نصبه الياء لانه مثنى"
                                                elif word.endswith("ينَ"):
                                                    x += ".مفعول به منصوب و علمة نصبه الياء لانه جمع مذكر سالم"
                                                elif word.endswith("ِات"):
                                                    x += ".مفعول به منصوب وعلامة نصبه الكسرة لأنه جمع مؤنث سالم"
                                                elif word in ["أباك", "أخاك", "حماك", "فاك", "ذا"]:
                                                    x += ".مفعول به منصوب وعلامة رفعه الياء لأنه من الاسماء الخمسة"
                                                else:
                                                    x += ".مفعول به منصوب و علمة نصبه الفتحة لانه مفرد أو جمع تكسير"
                                    elif next((word.removesuffix(s) for s in ["نا","وه","ني","ي","كَ","كِ","كما","كم","كن","هُ","ها","هما","هم","هن","تُما","تُنَّ","تُم","تَ","تِ","تُ","تْ","ت","نَ","نا","وا","ُوا","َا"] if word.endswith(s)), word).endswith("َ") and not word.startswith("ال"):
                                                                                                        iv = True
                                                                                                        verb = word
                                                                                                        if word.endswith(("تْ","َا")) or not word.endswith(("تُما","تُنَّ","تُم","تَ","تِ","تُ","ت","نَ","نا","َا")):
                                                                                                            x += ".فعل ماضي مبني بالفتح"
                                                                                                        elif  word.endswith(("وا","ُوا")):
                                                                                                            x += ".فعل ماضي مبني بالضم"
                                                                                                        if word.endswith(("تُما","تُنَّ","تُم","تَ","تِ","تُ","ت","نَ","نا")):
                                                                                                            x += ".فعل ماضي مبني بالسكون"
                                    elif ((word.startswith(("لأ","لت","لن","لي")) or words[words.index(word) - 1] in ["أن", "لن", "كي", "حتى","لم","لما"]) and (word.endswith("َ") or word.endswith("ْ"))) or (word.startswith(("سن","ست","سي","سأ","أ","ن","ت","ي")) and word.endswith(("ون","ين","ان","نا","وه","ني","كَ","كِ","كما","كم","كن","هُ","ها","هما","هم","هن","تُما","تُنَّ","تُم","تَ","تِ","تُ","تْ","ت","نَ","نا",))) or (word.startswith(("سن","ست","سي","سأ","أ","ي","ت","ن")) and word.endswith("ُ")) and not( word in ["أبوك", "أخوك", "حموك", "فوك", "ذو"]):
                                                                                                        iv = True
                                                                                                        verb = word
                                                                                                        if word.startswith(("لأ","لت","لن","لي")) and not word.endswith(("ون","ان","ين")):
                                                                                                            x += ".فعل مضارع منصوب وعلامة نصبه الفتحة"
                                                                                                        elif word.endswith(("ون","ان","ين")):
                                                                                                            x += ".فعل مضارع مرفوع، وعلامة رفعه ثبوت النون"
                                                                                                        elif word.endswith("نَ"):
                                                                                                            x += ".فعل مضارع مبني على السكون"
                                                                                                        elif  words[words.index(word) - 1] in ["أن", "لن", "كي", "حتى"] and not word.endswith(("ون","ان","ين")):
                                                                                                            x += ".فعل مضارع منصوب وعلامة نصبه الفتحة"
                                                                                                        elif words[words.index(word) - 1] in ["لم","لما"] and not word.endswith(("ون","ان","ين")):
                                                                                                            x += "فعل مضارع مجزوم و علامة جزمه السكون"
                                                                                                        else:
                                                                                                            x += ".فعل مضارع مرفوع، وعلامة رفعه الضمة"
                                    elif sum(1 for char in verb if char in word.removesuffix("").removesuffix("ًا")) / len(word.removesuffix("َة").removesuffix("ًا")) * 100 > 50 and word.endswith(("ًا","ًة")):
                                        print(sum(1 for char in verb if char in word.removesuffix("ًة").removesuffix("ًا")) / len(word.removesuffix("").removesuffix("ًا")) * 100)
                                        x += ".مفعول مطلق منصوب و علامة نصبه الفتحة"
                                    elif ((word.endswith(("ًا","ًة"))) and not (words[words.index(word)-1] in ["و"] or words[words.index(word)+1] in ["من", "الى", "عن", "على", "في"] or words[words.index(word)+1].startswith("بال") or words[words.index(word)+1].startswith("كال") or words[words.index(word)+1].startswith("لل") or (sum(1 for char in verb if char in word.removesuffix("ًة").removesuffix("ًا")) / len(verb) * 100 > 50))) or word in ["صباحًا","مساءً","ليلًا","فجرًا","ظهرًا","عصرًا","مغربًا","عشاءً","صيفًا","شتاءً","ربيعًا","خريفًا","نهارًا","ليلًا","َفوق","تحتَ","يمينًا","يسارًا","أمامًا","خلفًا","يمينَ","يسارَ","أمامَ","خلفَ","حيث","منذ"]:
                                        if word in ["منذ","حيث"]:
                                            x += ".مفعول فيه مبنى على الضم"
                                        else:
                                            x += ".مفعول فيه منصوب و علامة نصبه الفتحة"
                                    elif ((word.endswith(("ًا", "ًة"))and (words[words.index(word)+1] in ["من", "الى", "عن", "على", "في"] or words[words.index(word)+1].startswith(("بال", "كال", "لل"))) and not (sum(1 for char in verb if char in word.removesuffix("ًة").removesuffix("ًا")) / len(word.removesuffix(word.removesuffix("ًة").removesuffix("ًا"))) * 100 > 50))):
                                        x += ".مفعول لاجله منصوب و علامة نصبه الفتحة"
                                    elif (word.endswith(("ًا","ًة"))) and words[words.index(word)-1] in ["و"] and words[words.index(word)-2] == verb:
                                        x += ".مفعول معه منصوب و علامة نصبه الفتحة"
                                    elif  not words[words.index(word)-1].startswith("ال") and word.startswith("ال") and not ((words[words.index(word)-1] in ["من", "الى", "عن", "على", "في"]) or word.startswith("بال") or word.startswith("كال") or word.startswith("لل"))and not words[0] == word  and not words[words.index(word)] in ["من", "الى", "عن", "على", "في","أن", "لن", "كي", "حتى","لم","لما"]:
                                        if word.endswith("ين"):
                                            x += ".مضاف إليه مجرور وعلامة جره الياء لأنه مثنى "
                                        elif word.endswith("ينَ"):
                                            x += ".مضاف إليه مجرور وعلامة جره الياء لأنه جمع مذكر سالم"
                                        elif word.endswith('ات'):
                                            x += ".مضاف إليه مجرور وعلامة جره الكسرة لأنه جمع مؤنث سالم"
                                        elif word in ["أبيك", "أخيك", "حميك", "فيك", "ذي"]:
                                            x += ".مضاف إليه مجرور وعلامة رفعه الواو لأنه من الاسماء الخمسة"
                                        else:
                                            x += ".مضاف إليه مجرور وعلامة جره الكسرة لأنه مفرد أو جمع تكسير"
                                    elif ((word.startswith("ال") and words[words.index(word)-1].startswith("ال") and (word.endswith("َ") and words[words.index(word)-1].endswith("َ") or  word.endswith("ُ") and words[words.index(word)-1].endswith("ُ")) ) or (word.endswith("ةً") and words[words.index(word)-1].endswith("ةً")) or (word.endswith("ة") and words[words.index(word)-1].endswith("ة") and not (word.startswith(("بال","لل","كال"))) or (word.endswith("ة") and words[words.index(word)-1].startswith("ال") and not word.startswith(("بال","لل","كال")) or (word.endswith("ًا") and words[words.index(word)-1].endswith("ًا")) and not words[words.index(word)-1].endswith(("ي","كَ","كِ","كما","كم","كن","هُ","ها","هما","هم","هن")) or words[words.index(word)-1].endswith(("ينَ","ينَ","َ","ا","ين")) or words[words.index(word)+1].endswith(("ين","ينَ","ينَ","َ","ا")) and not words[words.index(word)-1].endswith(("تُما","تُنَّ","تُم","تَ","تِ","تُ","ت","نَ","نا","َا","ون","ان")) or words[words.index(word)-1].endswith(("ون","ين","َ")) or words[words.index(word)+1].endswith(("ون","ين","َ"))) and not words[0] == word and not (words[words.index(word)-1] in ["و"] or words[words.index(word)+1] in ["من","الى","عن","على","في"] or words[words.index(word)+1].startswith("بال") or words[words.index(word)+1].startswith("كال") or words[words.index(word)+1].startswith("لل") or (sum(1 for char in verb if char in word.removesuffix("ًة").removesuffix("ًا")) / len(verb) * 100 > 50)) and not (words[words.index(word)-1] in ["من","الى","عن","على","في"]) or word.startswith("بال") or word.startswith("كال") or word.startswith("لل") and not (words[words.index(word)-1].endswith(("ي","كَ","كِ","كما","كم","كن","هُ","ها","هما","هم","هن")) or words[words.index(word)-1].endswith(("ينَ","ينَ","َ","ا","ين")) or words[words.index(word)+1].endswith(("ين","ينَ","ينَ","َ","ا"))) and not word.endswith(("ين","ينَ","َ","ا","ًا")))) and not ((words[words.index(word)-1].endswith(("ي","كَ","كِ","كما","كم","كن","هُ","ها","هما","هم","هن")) or words[words.index(word)-1].endswith(("ينَ","ينَ","َ","ا","ين")) or words[words.index(word)+1].endswith(("ين","ينَ","ينَ","َ","ا"))) and not word.endswith(("ين","ينَ","ينَ","َ","ا","ًا"))):
                                                            if (words[words.index(word)-2].endswith(("ي","كَ","كِ","كما","كم","كن","هُ","ها","هما","هم","هن")) or words[words.index(word)-2].endswith(("ينَ","ينَ","َ","ا","ين")) or (words[words.index(word)+1].endswith(("ين","ينَ","ينَ","َ","ا")) and not word.endswith(("َ","َا")) and not words[words.index(word)-1].endswith(("َ","َا")))) and not (word.endswith("ةً") and words[words.index(word)-1].endswith("ًة")):
                                                                      if word.endswith("ان"):
                                                                                              x += ".نعت مرفوع وعلامة رفعه الألف لأنه مثنى"
                                                                      elif word.endswith("ون"):
                                                                                               x += ".نعت مرفوع وعلامة رفعه الواو لأنه جمع مذكر سالم"
                                                                      elif word.endswith("اتُ"):
                                                                                              x += ".نعت مرفوع وعلامة رفعه الضمة لأنه جمع مؤنث سالم"
                                                                      else:
                                                                                              x += ".نعت مرفوع وعلامة رفعه الضمة لأنه مفرد أو جمع تكسير"
                                                            elif (words[words.index(word)-2].endswith(("تُما","تُنَّ","تُم","تَ","تِ","تُ","ت","نَ","نا","َا","ون","ان")) or  words[words.index(word)-2].endswith(("ون","ين","َ")) or words[words.index(word)+1].endswith(("ون","ين","َ")) or word.endswith("َ") and words[words.index(word)-1].endswith("َ")) or (word.endswith("ةً") and words[words.index(word)-1].endswith("ًة")):
                                                                    if word.endswith("ينِ"):
                                                                                                                x += ".نعت منصوب و علمة نصبه الياء لانه مثنى"
                                                                    elif word.endswith("ينَ"):
                                                                                                                x += ".نعت منصوب و علمة نصبه الياء لانه جمع مذكر سالم"
                                                                    elif word.endswith("اتِ"):
                                                                                                                x += ".نعت به منصوب وعلامة نصبه الكسرة لأنه جمع مؤنث سالم"
                                                                    else:
                                                                                                                x += ".نعت منصوب و علمة نصبه الفتحة لانه مفرد أو جمع تكسير"
                                                                                                                
                                                            else:
                                                                    
                                                                    if word.endswith("ينِ"):
                                                                                                            x += ".نعت مجرور وعلامة جره الياء لأنه مثنى "
                                                                    elif word.endswith("ينَ"):
                                                                                                            x += ".نعت مجرور وعلامة جره الياء لأنه جمع مذكر سالم"
                                                                    elif word.endswith("اتِ"):
                                                                                                            x += ".نعت مجرور وعلامة جره الكسرة لأنه جمع مؤنث سالم"
                                                                    else:
                                                                                                            x += ". نعت مجرور وعلامة جره الكسرة لأنه مفرد أو جمع تكسير"
                                    
                else:
                    if ((word.endswith(("ًا","ًة"))) and not (words[words.index(word)-1] in ["و"] or words[words.index(word)+1] in ["من", "الى", "عن", "على", "في"] or words[words.index(word)+1].startswith("بال") or words[words.index(word)+1].startswith("كال") or words[words.index(word)+1].startswith("لل") or (sum(1 for char in verb if char in word.removesuffix("ًة").removesuffix("ًا")) / len(verb) * 100 > 50))) or word in ["صباحًا","مساءً","ليلًا","فجرًا","ظهرًا","عصرًا","مغربًا","عشاءً","صيفًا","شتاءً","ربيعًا","خريفًا","نهارًا","ليلًا","َفوق","تحتَ","يمينًا","يسارًا","أمامًا","خلفًا","يمينَ","يسارَ","أمامَ","خلفَ"]:
                        if word in ["منذ","حيث"]:
                            x += ".مفعول فيه مبنى على الضم"
                        else:
                            x += ".مفعول فيه منصوب و علامة نصبه الفتحة"
                    elif words[words.index(word)-1] in ["و","ثم","أو"] and not words[0] == word:
                                                        print(word)   
                                                        if word.endswith(("ُ","ان","ون")):
                                                                if word.endswith("ان"):
                                                                                                    x += ".اسم معطوف مرفوع وعلامة رفعه الألف لأنه مثنى "
                                                                elif word.endswith("ون"):
                                                                                                     x += ".اسم معطوف مرفوع وعلامة رفعه الواو لأنه جمع مذكر سالم"
                                                                elif word.endswith("ات"):
                                                                                                    x += ".اسم معطوف مرفوع وعلامة رفعه الضمة لأنه جمع مؤنث سالم"
                                                                elif word in ["أنا", "نحن","أنت", "أنتما", "أنتم", "أنتن","هو", "هي", "هما", "هم", "هن"]:
                                                                                                    x += ".ضمير منفصل مبني في محل رفع اسم معطوف"
                                                                elif word in ["أبوك", "أخوك", "حموك", "فوك", "ذو"]:
                                                                                                    x += "اسم معطوف مرفوع وعلامة رفعه الواو لأنه من الاسماء الخمسة"
                                                                else:
                                                                                                    x += ".اسم معطوف مرفوع وعلامة رفعه الضمة لأنه مفرد أو جمع تكسير"
                                                        elif word.endswith(("اتِ","ينَ","ينِ","َ","ًا")) and not (words[words.index(word)-3] in ["من", "الى", "عن", "على", "في"] or words[words.index(word)-3].startswith(("كال","لل","بال"))):
                                                                if word.endswith("ينِ"):
                                                                                                                x +=  ".اسم معطوف منصوب و علمة نصبه الياء لانه مثنى"
                                                                elif word.endswith("ينَ"):
                                                                                                                x += ".اسم معطوف منصوب و علمة نصبه الياء لانه جمع مذكر سالم"
                                                                elif word.endswith("ِات"):
                                                                                                                x += ".اسم معطوف منصوب وعلامة نصبه الكسرة لأنه جمع مؤنث سالم"
                                                                elif word in ["أباك", "أخاك", "حماك", "فاك", "ذا"]:
                                                                                                                x += ".اسم معطوف منصوب وعلامة رفعه الياء لأنه من الاسماء الخمسة"
                                                                else:
                                                                                                                x += ".اسم معطوف منصوب و علمة نصبه الفتحة لانه مفرد أو جمع تكسير"
                                                        elif (words[words.index(word)-3] in ["من", "الى", "عن", "على", "في"] or words[words.index(word)-3].startswith(("كال","لل","بال"))) or (word.endswith("ِ")):
                                                                if word.endswith("ينِ"):
                                                                                        x += ".اسم معطوف مجرور وعلامة جره الياء لأنه مثنى "
                                                                elif word.endswith("ينَ"):
                                                                                        x += ".اسم معطوف مجرور وعلامة جره الياء لأنه جمع مذكر سالم"
                                                                elif word.endswith("ات"):
                                                                                        x += ".اسم معطوف مجرور وعلامة جره الكسرة لأنه جمع مؤنث سالم"
                                                                elif word in ["أبيك", "أخيك", "حميك", "فيك", "ذي"]:
                                                                                        x += "اسم معطوف مجرور وعلامة رفعه الواو لأنه من الاسماء الخمسة"
                                                                else:
                                                                                        x += ".اسم معطوف مجرور وعلامة جره الكسرة لأنه مفرد أو جمع تكسير"
                    elif next((word.removesuffix(s) for s in ["نا","وه","ني","ي","كَ","كِ","كما","كم","كن","هُ","ها","هما","هم","هن","تُما","تُنَّ","تُم","تَ","تِ","تُ","تْ","ت","نَ","نا","وا","ُوا","َا"] if word.endswith(s)), word).endswith("َ") and not word.startswith("ال"):
                                iv = True
                                verb = word
                                if word.endswith(("تْ","َا")) or not word.endswith(("تُما","تُنَّ","تُم","تَ","تِ","تُ","ت","نَ","نا","َا")):
                                    x += ".فعل ماضي مبني بالفتح"
                                elif  word.endswith(("وا","ُوا")):
                                    x += ".فعل ماضي مبني بالضم"
                                if word.endswith(("تُما","تُنَّ","تُم","تَ","تِ","تُ","ت","نَ","نا")):
                                    x += ".فعل ماضي مبني بالسكون"
                    elif ((word.startswith(("لأ","لت","لن","لي")) or words[words.index(word) - 1] in ["أن", "لن", "كي", "حتى","لم","لما"]) and (word.endswith("َ") or word.endswith("ْ"))) or (word.startswith(("سن","ست","سي","سأ","أ","ن","ت","ي")) and word.endswith(("ون","ين","ان","نا","وه","ني","كَ","كِ","كما","كم","كن","هُ","ها","هما","هم","هن","تُما","تُنَّ","تُم","تَ","تِ","تُ","تْ","ت","نَ","نا",))) or (word.startswith(("سن","ست","سي","سأ","أ","ي","ت","ن")) and word.endswith("ُ")):
                                iv = True
                                verb = word
                                if word.startswith(("لأ","لت","لن","لي")) and not word.endswith(("ون","ان","ين")):
                                    x += ".فعل مضارع منصوب وعلامة نصبه الفتحة"
                                elif word.endswith(("ون","ان","ين")):
                                    x += ".فعل مضارع مرفوع، وعلامة رفعه ثبوت النون"
                                elif word.endswith("نَ"):
                                    x += ".فعل مضارع مبني على السكون"
                                elif  words[words.index(word) - 1] in ["أن", "لن", "كي", "حتى"] and not word.endswith(("ون","ان","ين")):
                                    x += ".فعل مضارع منصوب وعلامة نصبه الفتحة"
                                elif words[words.index(word) - 1] in ["لم","لما"] and not word.endswith(("ون","ان","ين")):
                                    x += ".فعل مضارع مجزوم و علامة جزمه السكون"
                                else:
                                    x += ".فعل مضارع مرفوع، وعلامة رفعه الضمة"
                    if (words[words.index(word)-1] in ["إنَّ","أن","كأن","لكن","ليت","لعل"] or words[words.index(word)+1].endswith(("ون","ان","ُ"))) and not word.endswith(("ون","ان","ُ")):
                        if word.endswith("ينِ"):
                            x += f".اسم {an} منصوب و علمة نصبه الياء لانه مثنى"
                        elif word.endswith("ينَ"):
                            x += f".اسم {an} منصوب و علمة نصبه الياء لانه جمع مذكر سالم"
                        elif word.endswith("اتِ"):
                            x += f".اسم {an} منصوب وعلامة نصبه الكسرة لأنه جمع مؤنث سالم"
                        elif word in ["أباك", "أخاك", "حماك", "فاك", "ذا"]:
                            x += f".اسم {an} منصوب وعلامة رفعه الياء لأنه من الاسماء الخمسة"
                        else:
                            x += f".اسم {an} منصوب و علمة نصبه الفتحة لانه مفرد أو جمع تكسير"
                    if (words[words.index(word)-1] in ["إنَّ","أن","كأن","لكن","ليت","لعل"] or words[words.index(word)-1].endswith(("ينَ","ينَ","َ","ا","ين","اتِ")) or words[words.index(word)+1].endswith(("ين","ينَ","ينَ","َ","ا","اتِ"))) and not word.endswith(("ين","ينَ","ينَ","َ","ا","ًا","اتِ")):
                        if word.endswith("ان"):
                            x += f".خبر {an} مرفوع وعلامة رفعه الألف لأنه مثنى"
                        elif word.endswith("ون"):
                            x += f".خبر {an} مرفوع وعلامة رفعه الواو لأنه جمع مذكر سالم"
                        elif word.endswith("اتُ"):
                            x += f".خبر {an} مرفوع وعلامة رفعه الضمة لأنه جمع مؤنث سالم"
                        elif word in ["أنا", "نحن","أنت", "أنتما", "أنتم", "أنتن","هو", "هي", "هما", "هم", "هن"]:
                            x += f".ضمير منفصل مبني في محل رفع خبر {an}"
                        elif word in ["أبوك", "أخوك", "حموك", "فوك", "ذو"]:
                            x += f".خبر {an} مرفوع وعلامة رفعه الواو لأنه من الاسماء الخمسة"
                        else:
                            x += f".خبر {an} مرفوع وعلامة رفعه الضمة لأنه مفرد أو جمع تكسير"
                    if ((word.startswith("ال") and words[words.index(word)-1].startswith("ال")) or (word.endswith("ة") and words[words.index(word)-1].endswith("ة")) or (word.endswith("ة") and words[words.index(word)-1].startswith("ال")) or (word.endswith("ًا") and words[words.index(word)-1].endswith("ًا")) and not   words[words.index(word)-1].endswith(("ي","كَ","كِ","كما","كم","كن","هُ","ها","هما","هم","هن")) or words[words.index(word)-1].endswith(("ينَ","ينَ","َ","ا","ين")) or words[words.index(word)+1].endswith(("ين","ينَ","ينَ","َ","ا")) and not words[words.index(word)-1].endswith(("تُما","تُنَّ","تُم","تَ","تِ","تُ","ت","نَ","نا","َا","ون","ان")) or  words[words.index(word)-1].endswith(("ون","ين","َ")) or words[words.index(word)+1].endswith(("ون","ين","َ")) and not words[0] == word) and not ((words[words.index(word)-1] in ["إنَّ","أن","كأن","لكن","ليت","لعل"] or words[words.index(word)+1].endswith(("ون","ان","ُ"))) and not word.endswith(("ون","ان","ُ"))) and not ((words[words.index(word)-1] in ["إنَّ","أن","كأن","لكن","ليت","لعل"] or words[words.index(word)-1].endswith(("ينَ","ينَ","َ","ا","ين")) or words[words.index(word)+1].endswith(("ين","ينَ","ينَ","َ","ا"))) and not word.endswith(("ين","ينَ","ينَ","َ","ا","ًا"))):
                        print(word)
                        if (words[words.index(word)-2].endswith(("ي","كَ","كِ","كما","كم","كن","هُ","ها","هما","هم","هن")) or words[words.index(word)-2].endswith(("ينَ","ينَ","َ","ا","ين")) or words[words.index(word)+1].endswith(("ين","ينَ","ينَ","َ","ا"))) or (words[1] == word) or (words[1] == word) and not (word.endswith("َ") and not words[words.index(word)-1].endswith("َ")):
                                  if word.endswith("ان"):
                                                          x += ".نعت مرفوع وعلامة رفعه الألف لأنه مثنى"
                                  elif word.endswith("ون"):
                                                           x += ".نعت مرفوع وعلامة رفعه الواو لأنه جمع مذكر سالم"
                                  elif word.endswith("ات"):
                                                          x += ".نعت مرفوع وعلامة رفعه الضمة لأنه جمع مؤنث سالم"
                                  else:
                                                          x += ".نعت مرفوع وعلامة رفعه الضمة لأنه مفرد أو جمع تكسير"
                        elif words[words.index(word)-2].endswith(("تُما","تُنَّ","تُم","تَ","تِ","تُ","ت","نَ","نا","َا","ون","ان")) or  words[words.index(word)-2].endswith(("ون","ين","َ")) or words[words.index(word)+1].endswith(("ون","ين","َ")) or( word.endswith("َ") and words[words.index(word)-1].endswith("َ")):
                                if word.endswith("ينِ"):
                                                                            x += ".نعت منصوب و علمة نصبه الياء لانه مثنى"
                                elif word.endswith("ينَ"):
                                                                            x += ".نعت منصوب و علمة نصبه الياء لانه جمع مذكر سالم"
                                elif word.endswith("اتُ"):
                                                                            x += ".نعت به منصوب وعلامة نصبه الكسرة لأنه جمع مؤنث سالم"
                                else:
                                                                            x += ".نعت منصوب و علمة نصبه الفتحة لانه مفرد أو جمع تكسير"
                                                                            
                        else:
                                
                                if word.endswith("ينِ"):
                                                                        x += ".نعت مجرور وعلامة جره الياء لأنه مثنى "
                                elif word.endswith("ينَ"):
                                                                        x += ".نعت مجرور وعلامة جره الياء لأنه جمع مذكر سالم"
                                elif word.endswith("اتِ"):
                                                                        x += ".نعت مجرور وعلامة جره الكسرة لأنه جمع مؤنث سالم"
                                else:
                                                                        x += ". نعت مجرور وعلامة جره الكسرة لأنه مفرد أو جمع تكسير"
                    elif  not words[words.index(word)-1].startswith("ال") and word.startswith("ال") and not ((words[words.index(word)-1] in ["من", "الى", "عن", "على", "في"]) or word.startswith("بال") or word.startswith("كال") or word.startswith("لل"))and not words[0] == word  and not words[words.index(word)] in ["من", "الى", "عن", "على", "في","أن", "لن", "كي", "حتى","لم","لما"]:
                                        if word.endswith("ين"):
                                            x += ".مضاف إليه مجرور وعلامة جره الياء لأنه مثنى "
                                        elif word.endswith("ينَ"):
                                            x += ".مضاف إليه مجرور وعلامة جره الياء لأنه جمع مذكر سالم"
                                        elif word.endswith('اتِ'):
                                            x += ".مضاف إليه مجرور وعلامة جره الكسرة لأنه جمع مؤنث سالم"
                                        else:
                                            x += ".مضاف إليه مجرور وعلامة جره الكسرة لأنه مفرد أو جمع تكسير"
                    else:
                        if not ((words[words.index(word)-1] in ["إنَّ","أن","كأن","لكن","ليت","لعل"] or words[words.index(word)-1].endswith(("ينَ","ينَ","َ","ا","ين")) or words[words.index(word)+1].endswith(("ين","ينَ","ينَ","َ","ا"))) and not word.endswith(("ين","ينَ","ينَ","َ","ا","ًا"))):
                            pass
                        else:
                            if word.endswith("ان"):
                                                          x += ".خبر مرفوع وعلامة رفعه الألف لأنه مثنى"
                            elif word.endswith("ون"):
                                                          x += ".خبر مرفوع وعلامة رفعه الواو لأنه جمع مذكر سالم"
                            elif word.endswith("ات"):
                                                          x += ".خبر مرفوع وعلامة رفعه الضمة لأنه جمع مؤنث سالم"
                            elif word in ["أنا", "نحن","أنت", "أنتما", "أنتم", "أنتن","هو", "هي", "هما", "هم", "هن"]:
                                                          x += ".ضمير منفصل مبني في محل رفع خبر"
                            elif word in ["أبيك", "أخيك", "حميك", "فيك", "ذي"]:
                                                          x += ".مضاف إليه مجرور وعلامة رفعه الواو لأنه من الاسماء الخمسة"
                            else:
                                                          x += ".خبر مرفوع وعلامة رفعه الضمة لأنه مفرد أو جمع تكسير"
    x_l = [item for item in x.split(".") if item.strip()]
    print(x_l)
    try:
        print(x_l[words.index(t)][::-1])
    except Exception as d:
        print(f"ERR1:  جملة اعرابها مفقود او تم حقن كود اسسيمبلي مسحه من الرام (حالة نادرة) او عدد نتائج الإعراب لا يطابق عدد الكلمات :{d}")