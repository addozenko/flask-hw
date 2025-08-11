import requests

create_response = requests.post('http://localhost:5000/ads',
                         json={'title':'Заголовок','description':'Описание','owner':'Иван'})   

get_response = requests.get('http://localhost:5000/ads/bd33b0f9-38dd-42e3-a662-d0b3e0e58b44')
del_response = requests.delete('http://localhost:5000/ads/bd33b0f9-38dd-42e3-a662-d0b3e0e58b44')
patch_response = requests.patch('http://localhost:5000/ads/e86b2e91-fe5d-42d9-8660-e4f28a728aa8',
                                json={'title':'Заголовок_1','description':'Описание_1'})
print(patch_response.status_code)
print(patch_response.json())