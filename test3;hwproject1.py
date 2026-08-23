import random
import string

string_length = 12
character_pool = string.ascii_letters + string.digits
random_string = ''.join(random.choices(character_pool, k=string_length))
print(random_string)
