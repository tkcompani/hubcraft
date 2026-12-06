import uuid

from django.conf import global_settings

#generate ref for reserved user account
def account_reference_generator():
    prefix = "acc_"
    suffix = str(uuid.uuid4())[3:11]

    ref_code = prefix + suffix

    return ref_code

#generate ref for payment obj's
def payment_reference_generator():
    prefix = "PAY_"
    suffix = str(uuid.uuid4())[2:18]

    ref_code = prefix + suffix

    return ref_code


#PAYMENT SERVICES - logic
import http.client as http_client
import socket
import json
import requests
import os

from dotenv import load_env

# init environment vars
load_env()

#creds
PAYSTACK_SECRET_KEY = os.environ.get("PAY_SECRET_KEY", "")
PAYSTACK_PUBLIC_KEY = os.environ.get("PAY_PUBLIC_KEY", "")
PAYSTACK_BASE_URL = "https://api.paystack.co"


def initialize_paystack_payment(email, amount, reference):

    try:
        # Using http.client here, so study its approach
        conn = http_client.HTTPSConnection("api.paystack.co", timeout=10)

        headers = {
                    'Authorization': f"Bearer {PAYSTACK_SECRET_KEY}",
                    'Content-Type': "application/json"
                }

        # below payload - can be replaced with json format or dict format, but this is a str format that is parsed to json.loads() below, so it works fine
        payload = "{\n \"amount\": " + str(int(amount * 100)) + ",\n \"email\": \"" + email + "\",\n \"reference\": \"" + reference + "\"}"

        conn.request("POST", "/transaction/initialize", payload, headers=headers)

        res = conn.getresponse()
        data = res.read()
        response_text = data.decode("utf-8")

        return json.loads(response_text) # response_text is parsed here

    except socket.gaierror:
        print("DNS failed - can't reach api.monnify.com. Check internet/DNS")
    except json.JSONDecodeError:
        print("Failed to decode JSON from access token response:", data)
    except Exception as e:
        print(f"Other error: {e}")

def verify_paystack_payment(reference):

    try:
        # Uisng requests library here, so study its approach
        url = f"{PAYSTACK_BASE_URL}/transaction/verify/{reference}"

        headers = {
            'Authorization': f"Bearer {PAYSTACK_SECRET_KEY}"
            }

        response = requests.get(url, headers=headers)

        return response.json()  # Return the JSON response directly

    except socket.gaierror:
        print("DNS failed - can't reach api.monnify.com. Check internet/DNS")
    except Exception as e:
        print(f"Other error: {e}")


#Console test
#print(verify_paystack_payment("test_ref3"))

