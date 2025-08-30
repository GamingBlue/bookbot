def get_num_words(text):
    list=text.split()
    return len(list)
    
def get_num_letters(text):
    words=text.split()
    dict={}
    for word in words:
        for letter in word:
            if letter.lower() in dict:
                current_counter= dict[letter.lower()]
                dict[letter.lower()]=current_counter+1
            else:
                dict[letter.lower()]=1
    
    return dict


def sort_on(items):
    return items["num"]   

#{"char": "b", "num": 4868}
def sort_dict(dict):
    list_dict=[]
    for letter in dict:
        new_dict={"char":letter, "num":dict[letter]}
        list_dict.append(new_dict)
    list_dict.sort(reverse=True, key=sort_on)
    return list_dict
  
  
   
#print(sort_dict({"b":3,"a":7}))        