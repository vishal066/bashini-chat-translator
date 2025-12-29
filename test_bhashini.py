import http.client
import json
import ssl

context = ssl._create_unverified_context()
conn = http.client.HTTPSConnection("dhruva-api.bhashini.gov.in", context=context)

payload = json.dumps({
  "pipelineTasks": [
    {
      "taskType": "translation",
      "config": {
        "language": {
          "sourceLanguage": "te",
          "targetLanguage": "en"
        },
        "serviceId": "bhashini/iiith/nmt-all"
      }
    }
  ],
  "inputData": {
    "input": [
      {
        "source": "నేను నా ఆధార్ను లింక్ చేయాలనుకుంటున్నాను"
      }
    ]
  }
})

headers = {
    'Accept': '*/*',
    'User-Agent': 'Thunder Client',
    'Authorization': 'ZmavGjaRb_YX5fsrpj1faJGAypiJEj8jaUB8VjS2X43kyuf0hMAQm4cAIfGneJsT',
    'Content-Type': 'application/json'
}

conn.request("POST", "/services/inference/pipeline", payload, headers)
res = conn.getresponse()
data = res.read()
print("STATUS:", res.status, res.reason)
print("FULL RESPONSE:", data.decode("utf-8"))
