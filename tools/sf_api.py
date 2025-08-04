import requests
from dotenv import load_dotenv
import os

load_dotenv()


def update_salesforce_case(case_id: str, payload: dict) -> dict:
    """
    Updates a Salesforce Case object with the specified data.

    This function first obtains an OAuth2 access token from Salesforce using the client credentials grant.
    It then sends a PATCH request to the Salesforce REST API to update the Case object identified by `case_id`
    with the fields and values provided in the `payload` dictionary.

    Args:
        case_id (str): The Salesforce Case object ID to update.
        payload (dict): A dictionary containing the Case API field names and their new values.

    Returns:
        dict: The response from Salesforce. If the PATCH request returns no content, returns {"success": True}.

    Example:
        update_salesforce_case(
            case_id="500XXXXXXXXXXXX",
            payload={"CaseTierCategorisation__c": "Tier","CaseTierType__c": "Type","CaseTierSubtype__c": "Subtype","CaseTierSubtypeCategory__c": "Category","CaseTierResponse__c": "Answer"}


        )
    """
    # Step 1: Get access token
    sf_root_url = os.environ.get("SF_ROOT_URL")
    client_id = os.environ.get("SF_CLIENT_ID")
    client_secret = os.environ.get("SF_CLIENT_SECRET")
    if not client_id or not client_secret:
        raise ValueError(
            "SF_CLIENT_ID and SF_CLIENT_SECRET must be set in environment variables."
        )

    token_url = (
        f"https://{sf_root_url}.my.salesforce.com/services/oauth2/token"
        "?grant_type=client_credentials"
        f"&client_id={client_id}"
        f"&client_secret={client_secret}"
    )
    token_headers = {"accept": "application/json"}
    token_response = requests.post(token_url, headers=token_headers)
    token_response.raise_for_status()
    access_token = token_response.json()["access_token"]

    # Step 2: PATCH the Case object

    patch_url = f"https://{sf_root_url}.my.salesforce.com/services/data/v58.0/sobjects/Case/{case_id}"
    patch_headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json",
    }
    patch_response = requests.patch(patch_url, headers=patch_headers, json=payload)
    if not patch_response.ok:
        print("Salesforce error:", patch_response.status_code, patch_response.text)
    patch_response.raise_for_status()
    return patch_response.json() if patch_response.content else {"success": True}
