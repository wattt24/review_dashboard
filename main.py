
@app.get("/lazada/auth/{store_id}")
async def lazada_auth(store_id: str):
    # สร้าง state ที่ unique
    state = lazada_generate_state(store_id)
    lazada_save_state_mapping_to_sheet(state, store_id)

    redirect_uri = LAZADA_REDIRECT_URL
    auth_url = (
        f"https://auth.lazada.com/oauth/authorize?"
        f"response_type=code"
        f"&client_id={LAZADA_APP_ID}"
        f"&redirect_uri={redirect_uri}"
        f"&state={state}"
        f"&force_auth=true"
        f"&country=th"
    )


    print(f"Generated state for store {store_id}: {state}")
    print(f"Redirecting to Lazada auth URL: {auth_url}")
    print(f"redirect_uri: {redirect_uri}")
    return RedirectResponse(auth_url, status_code=302)