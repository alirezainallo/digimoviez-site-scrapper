import requests
import json
from bale_token import token, user_id

# print("token:", bale_token.token)

def linkGen(method:str):
    return f"https://tapi.bale.ai/bot{token}/{method}"

def getMe():
    '''
    {
        "ok": true,
        "result": {
            "id": 1274908931,
            "is_bot": true,
            "first_name": "alirezainallo_bot",
            "last_name": "",
            "username": "alirezainallo_bot"
        }
    }
    '''
    res = requests.get(linkGen("getMe"), headers = {"Content-Type": "application/json"})
    #print(json.dumps(res.json(), indent=2,ensure_ascii=False))
    return json.dumps(res.json(), indent=2,ensure_ascii=False)
# print(getMe())

def getUpdate(offset:int = 0, limit:int = 0, timeout_s:int = 0):
    params = {}
    if offset:
        params["offset"] = offset
    if limit:
        params["limit"] = limit
    if timeout_s:
        params["timeout"] = timeout_s
    res = requests.get(linkGen("getUpdates"), params=params, headers = {"Content-Type": "application/json"})
    #print(json.dumps(res.json(), indent=2,ensure_ascii=False))
    return json.dumps(res.json(), indent=2,ensure_ascii=False)
# print(getUpdate())

def setWebhook(webHookUrl:str):
    params = {"url":webHookUrl}
    res = requests.get(linkGen("setWebhook"), params=params, headers = {"Content-Type": "application/json"})
    #print(json.dumps(res.json(), indent=2,ensure_ascii=False))
    return json.dumps(res.json(), indent=2,ensure_ascii=False)
def getWebhookInfo():
    res = requests.get(linkGen("getWebhookInfo"), headers = {"Content-Type": "application/json"})
    #print(json.dumps(res.json(), indent=2,ensure_ascii=False))
    return json.dumps(res.json(), indent=2,ensure_ascii=False)
def sendMessage(chat_id, text:str, reply_to_message_id:int = 0):
    '''
    must add "reply_markup"
    '''
    params = {"chat_id":chat_id, "text": text}
    if reply_to_message_id:
        params["reply_to_message_id"] = reply_to_message_id
    res = requests.get(linkGen("sendMessage"), params=params, headers = {"Content-Type": "application/json"})
    #print(json.dumps(res.json(), indent=2,ensure_ascii=False))
    return json.dumps(res.json(), indent=2,ensure_ascii=False)
def getChat(chat_id):
    '''
    {
        "ok": true,
        "result": {
            "id": 310267747,
            "type": "private",
            "username": "alirezainallo",
            "first_name": "Alireza Inallo",
            "accent_color_id": 0,
            "max_reaction_count": 0,
            "accepted_gift_types": {
                "unlimited_gifts": false,
                "limited_gifts": false,
                "unique_gifts": false,
                "premium_subscription": false
            }
        }
    }
    '''
    params = {"chat_id":chat_id}
    res = requests.get(linkGen("getChat"), params=params, headers = {"Content-Type": "application/json"})
    #print(json.dumps(res.json(), indent=2,ensure_ascii=False))
    return json.dumps(res.json(), indent=2,ensure_ascii=False)
# print(getChat(310267747))
def getChatMembersCount(chat_id):
    '''
    {
        "ok": true,
        "result": 3
    }
    '''
    params = {"chat_id":chat_id}
    res = requests.get(linkGen("getChatMembersCount"), params=params, headers = {"Content-Type": "application/json"})
    #print(json.dumps(res.json(), indent=2,ensure_ascii=False))
    return json.dumps(res.json(), indent=2,ensure_ascii=False)
# print(getChatMembersCount(4897036483))
def pinChatMessage(chat_id, message_id:int):
    params = {"chat_id":chat_id, "message_id": message_id}
    res = requests.get(linkGen("pinChatMessage"), params=params, headers = {"Content-Type": "application/json"})
    #print(json.dumps(res.json(), indent=2,ensure_ascii=False))
    return json.dumps(res.json(), indent=2,ensure_ascii=False)
def unPinChatMessage(chat_id, message_id:int):
    params = {"chat_id":chat_id, "message_id": message_id}
    res = requests.get(linkGen("unPinChatMessage"), params=params, headers = {"Content-Type": "application/json"})
    #print(json.dumps(res.json(), indent=2,ensure_ascii=False))
    return json.dumps(res.json(), indent=2,ensure_ascii=False)
def unpinAllChatMessages(chat_id):
    params = {"chat_id":chat_id}
    res = requests.get(linkGen("unpinAllChatMessages"), params=params, headers = {"Content-Type": "application/json"})
    #print(json.dumps(res.json(), indent=2,ensure_ascii=False))
    return json.dumps(res.json(), indent=2,ensure_ascii=False)
def setChatTitle(chat_id, title:str):
    '''
    for grop or channel not privet chat
    '''
    params = {"chat_id":chat_id, "title": title}
    res = requests.get(linkGen("setChatTitle"), params=params, headers = {"Content-Type": "application/json"})
    #print(json.dumps(res.json(), indent=2,ensure_ascii=False))
    return json.dumps(res.json(), indent=2,ensure_ascii=False)
def setChatDescription(chat_id, description:str):
    '''
    for grop or channel not privet chat
    '''
    params = {"chat_id":chat_id, "description": description}
    res = requests.get(linkGen("setChatDescription"), params=params, headers = {"Content-Type": "application/json"})
    #print(json.dumps(res.json(), indent=2,ensure_ascii=False))
    return json.dumps(res.json(), indent=2,ensure_ascii=False)
def createChatInviteLink(chat_id):
    '''
    {
        "ok": true,
        "result": {
            "invite_link": "ble.ir/join/CTg6HE4NWk",
            "creator": {
                "id": 1274908931,
                "is_bot": true,
                "first_name": "alirezainallo_bot",
                "username": "alirezainallo_bot"
            },
            "creates_join_request": false,
            "is_primary": false,
            "is_revoked": false,
            "name": "",
            "expire_date": 0,
            "member_limit": 0,
            "pending_join_request_count": 0
        }
    }

    "need be bot with full access", for grop or channel not privet chat
    '''
    params = {"chat_id":chat_id}
    res = requests.get(linkGen("createChatInviteLink"), params=params, headers = {"Content-Type": "application/json"})
    #print(json.dumps(res.json(), indent=2,ensure_ascii=False))
    return json.dumps(res.json(), indent=2,ensure_ascii=False)
# print(createChatInviteLink(4897036483))
def exportChatInviteLink(chat_id):
    '''
    {
        "ok": true,
        "result": "ble.ir/join/CTg6HE4NWk"
    }
    
    "need be bot with full access", for grop or channel not privet chat   
    '''
    params = {"chat_id":chat_id}
    res = requests.get(linkGen("exportChatInviteLink"), params=params, headers = {"Content-Type": "application/json"})
    # print(json.dumps(res.json(), indent=2,ensure_ascii=False))
    # return res.json()["result"]
    return json.dumps(res.json(), indent=2,ensure_ascii=False)
# print(exportChatInviteLink(4897036483))
def editMessageText(chat_id, message_id:int, text:str):
    '''
    for just test  messages
    '''
    params = {"chat_id":chat_id, "message_id": message_id, "text": text}
    res = requests.get(linkGen("editMessageText"), params=params, headers = {"Content-Type": "application/json"})
    #print(json.dumps(res.json(), indent=2,ensure_ascii=False))
    return json.dumps(res.json(), indent=2,ensure_ascii=False)
def editMessageCaption(chat_id, message_id:int, caption:str):
    '''
    for with picture and video and media
    '''
    params = {"chat_id":chat_id, "message_id": message_id, "caption": caption}
    res = requests.get(linkGen("editMessageCaption"), params=params, headers = {"Content-Type": "application/json"})
    #print(json.dumps(res.json(), indent=2,ensure_ascii=False))
    return json.dumps(res.json(), indent=2,ensure_ascii=False)
def deleteMessage(chat_id, message_id:int):
    params = {"chat_id":chat_id, "message_id": message_id}
    res = requests.get(linkGen("deleteMessage"), params=params, headers = {"Content-Type": "application/json"})
    #print(json.dumps(res.json(), indent=2,ensure_ascii=False))
    return json.dumps(res.json(), indent=2,ensure_ascii=False)
def button_keyboard(keys:list, location:str = "", contact:str = "", resize_keyboard:bool = True):
    buttons = []
    for key in keys:
        buttons.append({"text":key})
    keyboard = {
        "keyboard": [
            buttons
        ],
        "resize_keyboard": True
    }
    if location:
        keyboard["keyboard"].append([{"text": location, "request_location": True}])
    if contact:
        keyboard["keyboard"].append([{"text": contact, "request_contact": True}])
    return keyboard
def add_inline_key(text:str, callback_data:str = "", url:str = ""):
    button = {"text": text}
    if callback_data:
        button["callback_data"] = callback_data
    if url:
        button["url"] = url
    return [button]
def inline_keyboard(keys:list):
    keyboard = {}
    keyboard["inline_keyboard"] = []
    for key in keys:
        keyboard["inline_keyboard"].append(key)
    return keyboard     
def creat_keyboard(chat_id, message:str, keyboard:dict):
    payload = {
        "chat_id": chat_id,
        "text": message,
        "reply_markup": keyboard
    }
    response = requests.post(linkGen("sendMessage"), json=payload)
    print(json.dumps(response.json(), indent=2,ensure_ascii=False))    
