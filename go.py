import requests


headers = {
    "Host": "api-ticketfront.interpark.com",
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
    "Origin": "https://tickets.interpark.com",
    "Referer": "https://tickets.interpark.com/",
    "Accept-Language": "ko-KR,ko;q=0.9",
    "Cookie": "userId=g9bHpvVjP5; _gcl_au=1.1.1137258949.1764142389; _kmpid=km|interpark.com|1764142389434|69a5f7e6-8902-461c-82b3-6442cb774f55; firstStep=/step2; _fbp=fb.1.1764142391808.93509610815192908; pcid=176431413949634445; ent%5Ftoken=P5Mk9J96q1XMSjw3WlwKQw%3D%3D; cgntId=ap-northeast-2:9fdb715b-63ac-c35f-1489-cd462204e864; ENT=nF2Zge63JcQw6a5GnqMU7w==.T/V8v05x9O2vdVF2Z1dXUw==; _gid=GA1.2.1945686868.1764657227; ent_onestop_channel=NOL; _ga_KQQ0TZ04DS=GS2.1.s1764723157$o4$g0$t1764723157$j60$l0$h0; id_token=eyJraWQiOiJFTGFnb1h6RksteExpR21OOVNQcy1fdDBRT0JNaXJvT3ZWbElpdGM2aS1NIiwiYWxnIjoiUlMyNTYifQ.eyJhY2Nlc3NfdG9rZW4iOiJDQkxwTmxSNXkrQnFuQWljM2RUZE4yREJYbGZSMCtBXC9xV0Nhd0hRNzI5allHOFRkdERQb2pCVTdGZGNwWitFdCIsInN1YiI6InE0NnlBVkVcL241cDQxM1wvdHZcL004M2c9PSIsImF1ZCI6InRvdXItcGMiLCJyZWZyZXNoX3Rva2VuIjoibksyUU5tZ1lrdXhTSHErR0hiek1UWmVKVWZ2dmZnMXhpQzl3cWVwMUJjcVZYb1VLenBZUkV4aUhreHVKektXdyIsImlzcyI6Imh0dHBzOlwvXC9hY2NvdW50cy5pbnRlcnBhcmsuY29tIiwicmVtZW1iZXJfbWUiOmZhbHNlLCJleHAiOjE3NjQ3NTIzMzYsImlzX25vbF9jb25uZWN0ZWQiOnRydWUsImlhdCI6MTc2NDc0NjkzNiwidmVyc2lvbiI6IjIuMCIsIm1ubyI6IjJ2cGx3NDNiS2htQTVoS0FXME9jamc9PSIsInNpZCI6InZzcHhJREVNSTdCVVpXWUQ4XC9jZFwvY01pdzBPNkdCSkdZN3hcL3hkWU8xY0E9In0.tMmuzRzad0s80IM1D41FCE3zlPt6K0lWULpJubXHuWJ_9Wp5kojoexuGO609xL0Lh9YcEwKiVX8oyCIJTMH_vvkJEwO7WPvDFuT1pWN42SZ0LDLi_EfR9O7LV8uqu91j2uCdtawSBhftk8MxtzES96-kxPYASjtOxclALy8zwxGMpcrgi4mSC4NsDoqQVcz2BLyFxDv_CSlh7jqZgsQIN2BTusLMxkoiOqGNLA98hHJ5Vv_1wyMRbcmKP25t3EHpD1A7lc5GnE3yF8xzyEZf5Zwgjf--I3NvPhNFK1A2qowIH8HX1CDQ7QpuCu7e1YbYMrH1O6rrkHSzdmoP-SiLKA; tempinterparkGUEST=2vplw43bKhmA5hKAW0Ocjg%3D%3D; interparkSNO=vspxIDEMI7BUZWYD8%2Fcd%2FcMiw0O6GBJGY7x%2FxdYO1cA%3D; __cf_bm=w54lpiClGI_cZircmwKLiv2qNurk2QS0WqeSS3Z33EE-1764746936-1.0.1.1-eEJcj2MX_Ljcq6iQHbXruzScNLF8rx6KRj_qeCMaLqy738Snwkj3qgDJQK.Xn5aOLNslex8S3.EMdxt2bUlxy5kxwUWweXTn9vEQDT2T_4g; _gcl_aw=GCL.1764746934.Cj0KCQiAubrJBhCbARIsAHIdxD8RBCL59FhsC-YfGijRcWSDmXY_ewWdN5aGWFaaDi_hvfFBRVTs_A8aAtsTEALw_wcB; _gcl_gs=2.1.k1$i1764746933$u56410734; ab.storage.userId.cd97b079-ff05-4967-873a-324050c2a198=%7B%22g%22%3A%222vplw43bKhmA5hKAW0Ocjg%3D%3D%22%2C%22c%22%3A1764747050261%2C%22l%22%3A1764747050262%7D; ab.storage.deviceId.cd97b079-ff05-4967-873a-324050c2a198=%7B%22g%22%3A%22b539a188-6cac-ca02-912e-1a91b5480a91%22%2C%22c%22%3A1764747050262%2C%22l%22%3A1764747050262%7D; cto_bundle=_YkBZ19tbm14QVVUNGNvT3RCMXFxeFdYcFFMd0VuQzNGam1PYnolMkZ1OVZlVE1uVnpxTiUyQnFMU1FVMnVwdEElMkJ4JTJGNHhtUEJTNThrTm0lMkI3Q05qYUVod2thUG91ZnRYMjBWMllMbEFaSGxTcDVMR0FMc2F2azBpT3BBclZtVm5xR1h3cjFQdm9lY1hnZGg4RXpCTVJXMkIlMkZVcXJncENNcVdMZk9BcjdtdDd1SXY3bEl5SHMlM0Q; interparkstamp=1776982739996223847467101640138325; TodayGoodsList=25016006,25013315,25014389,25014595,25012269,25012652,25004474,25013804,25017296; _ga=GA1.1.1660600447.1764142392; ab.storage.sessionId.cd97b079-ff05-4967-873a-324050c2a198=%7B%22g%22%3A%228b07b634-3b54-b3d0-a983-1633d8d93a94%22%2C%22e%22%3A1764750122924%2C%22c%22%3A1764747050261%2C%22l%22%3A1764748322924%7D; _ga_4SKTL7E8Q8=GS2.1.s1764746906$o11$g1$t1764748355$j60$l0$h0"
}

#Step 1.
def find_waiting_key():
    url = "https://api-ticketfront.interpark.com/v1/goods/25016006/waiting"
    params = {
        "channelCode": "pc",
        "preSales": "N",
        "playDate": "20251221",
        "playSeq": "003"
    }

    response = requests.get(url, headers=headers, params=params, verify=False)
    json_data = response.json()

    # data 필드만 추출
    waiting_key = json_data.get("data").split("key=")[1]
    print("waiting_key =", waiting_key)
    return waiting_key


# Step 2.
def get_waiting_lineup(waiting_key):
    url = "https://ent-waiting-api.interpark.com/waiting/api/line-up"
    params = {
        "key": waiting_key
    }

    headers = {
        "Host": "api-ticketfront.interpark.com",
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
        "Accept": "application/json, text/plain, */*",
        "Origin": "https://tickets.interpark.com",
        "Referer": "https://tickets.interpark.com/",
        "Accept-Language": "ko-KR,ko;q=0.9",
        "Content-Type": "application/json",
        "Cookie": "userId=g9bHpvVjP5; _gcl_au=1.1.1137258949.1764142389; _kmpid=km|interpark.com|1764142389434|69a5f7e6-8902-461c-82b3-6442cb774f55; firstStep=/step2; _fbp=fb.1.1764142391808.93509610815192908; pcid=176431413949634445; ent%5Ftoken=P5Mk9J96q1XMSjw3WlwKQw%3D%3D; cgntId=ap-northeast-2:9fdb715b-63ac-c35f-1489-cd462204e864; ENT=nF2Zge63JcQw6a5GnqMU7w==.T/V8v05x9O2vdVF2Z1dXUw==; _gid=GA1.2.1945686868.1764657227; ent_onestop_channel=NOL; _ga_KQQ0TZ04DS=GS2.1.s1764723157$o4$g0$t1764723157$j60$l0$h0; id_token=eyJraWQiOiJFTGFnb1h6RksteExpR21OOVNQcy1fdDBRT0JNaXJvT3ZWbElpdGM2aS1NIiwiYWxnIjoiUlMyNTYifQ.eyJhY2Nlc3NfdG9rZW4iOiJDQkxwTmxSNXkrQnFuQWljM2RUZE4yREJYbGZSMCtBXC9xV0Nhd0hRNzI5allHOFRkdERQb2pCVTdGZGNwWitFdCIsInN1YiI6InE0NnlBVkVcL241cDQxM1wvdHZcL004M2c9PSIsImF1ZCI6InRvdXItcGMiLCJyZWZyZXNoX3Rva2VuIjoibksyUU5tZ1lrdXhTSHErR0hiek1UWmVKVWZ2dmZnMXhpQzl3cWVwMUJjcVZYb1VLenBZUkV4aUhreHVKektXdyIsImlzcyI6Imh0dHBzOlwvXC9hY2NvdW50cy5pbnRlcnBhcmsuY29tIiwicmVtZW1iZXJfbWUiOmZhbHNlLCJleHAiOjE3NjQ3NTIzMzYsImlzX25vbF9jb25uZWN0ZWQiOnRydWUsImlhdCI6MTc2NDc0NjkzNiwidmVyc2lvbiI6IjIuMCIsIm1ubyI6IjJ2cGx3NDNiS2htQTVoS0FXME9jamc9PSIsInNpZCI6InZzcHhJREVNSTdCVVpXWUQ4XC9jZFwvY01pdzBPNkdCSkdZN3hcL3hkWU8xY0E9In0.tMmuzRzad0s80IM1D41FCE3zlPt6K0lWULpJubXHuWJ_9Wp5kojoexuGO609xL0Lh9YcEwKiVX8oyCIJTMH_vvkJEwO7WPvDFuT1pWN42SZ0LDLi_EfR9O7LV8uqu91j2uCdtawSBhftk8MxtzES96-kxPYASjtOxclALy8zwxGMpcrgi4mSC4NsDoqQVcz2BLyFxDv_CSlh7jqZgsQIN2BTusLMxkoiOqGNLA98hHJ5Vv_1wyMRbcmKP25t3EHpD1A7lc5GnE3yF8xzyEZf5Zwgjf--I3NvPhNFK1A2qowIH8HX1CDQ7QpuCu7e1YbYMrH1O6rrkHSzdmoP-SiLKA; tempinterparkGUEST=2vplw43bKhmA5hKAW0Ocjg%3D%3D; interparkSNO=vspxIDEMI7BUZWYD8%2Fcd%2FcMiw0O6GBJGY7x%2FxdYO1cA%3D; __cf_bm=w54lpiClGI_cZircmwKLiv2qNurk2QS0WqeSS3Z33EE-1764746936-1.0.1.1-eEJcj2MX_Ljcq6iQHbXruzScNLF8rx6KRj_qeCMaLqy738Snwkj3qgDJQK.Xn5aOLNslex8S3.EMdxt2bUlxy5kxwUWweXTn9vEQDT2T_4g; _gcl_aw=GCL.1764746934.Cj0KCQiAubrJBhCbARIsAHIdxD8RBCL59FhsC-YfGijRcWSDmXY_ewWdN5aGWFaaDi_hvfFBRVTs_A8aAtsTEALw_wcB; _gcl_gs=2.1.k1$i1764746933$u56410734; ab.storage.userId.cd97b079-ff05-4967-873a-324050c2a198=%7B%22g%22%3A%222vplw43bKhmA5hKAW0Ocjg%3D%3D%22%2C%22c%22%3A1764747050261%2C%22l%22%3A1764747050262%7D; ab.storage.deviceId.cd97b079-ff05-4967-873a-324050c2a198=%7B%22g%22%3A%22b539a188-6cac-ca02-912e-1a91b5480a91%22%2C%22c%22%3A1764747050262%2C%22l%22%3A1764747050262%7D; cto_bundle=_YkBZ19tbm14QVVUNGNvT3RCMXFxeFdYcFFMd0VuQzNGam1PYnolMkZ1OVZlVE1uVnpxTiUyQnFMU1FVMnVwdEElMkJ4JTJGNHhtUEJTNThrTm0lMkI3Q05qYUVod2thUG91ZnRYMjBWMllMbEFaSGxTcDVMR0FMc2F2azBpT3BBclZtVm5xR1h3cjFQdm9lY1hnZGg4RXpCTVJXMkIlMkZVcXJncENNcVdMZk9BcjdtdDd1SXY3bEl5SHMlM0Q; interparkstamp=1776982739996223847467101640138325; TodayGoodsList=25016006,25013315,25014389,25014595,25012269,25012652,25004474,25013804,25017296; _ga=GA1.1.1660600447.1764142392; ab.storage.sessionId.cd97b079-ff05-4967-873a-324050c2a198=%7B%22g%22%3A%228b07b634-3b54-b3d0-a983-1633d8d93a94%22%2C%22e%22%3A1764750122924%2C%22c%22%3A1764747050261%2C%22l%22%3A1764748322924%7D; _ga_4SKTL7E8Q8=GS2.1.s1764746906$o11$g1$t1764748355$j60$l0$h0"
    }

    response = requests.post(url, headers=headers, params=params, verify=False)
    print(response.text)
    # json_data = response.json()

    #print(json_data)


waiting_key = find_waiting_key()
get_waiting_lineup(waiting_key)




