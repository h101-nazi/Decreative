from fastapi import FastAPI, HTTPException, Request, Response
from pydantic import BaseModel
import os
from gtts import gTTS  # Import gTTS
from typing import Optional
from starlette.responses import StreamingResponse
import io

app = FastAPI()

class VoiceRequest(BaseModel):
    text: str
    language: Optional[str] = "en"  # Default to English

@app.post("/voice")
async def generate_voice(request: VoiceRequest):
    text = request.text
    language = request.language

    if not text:
        raise HTTPException(status_code=400, detail="Text is required")

    try:
        tts = gTTS(text=text, lang=language)
        # Save the audio to a BytesIO object
        mp3_fp = io.BytesIO()
        tts.write_to_fp(mp3_fp)
        mp3_fp.seek(0) # rewind to beginning of file

        return StreamingResponse(mp3_fp, media_type="audio/mpeg")


    except Exception as e:
        print(f"Error generating voice: {e}")
        raise HTTPException(status_code=500, detail=f"Voice generation failed: {str(e)}")


@app.post("/twiml")
async def twiml_endpoint(request: Request):
    """
    This endpoint will generate TwiML to handle the call flow
    (play prompt, gather input, and route based on input).
    """
    # This is a placeholder. In a real implementation,
    # you would generate TwiML based on the call state.
    # For now, it plays the prompt and gathers input.
    prompt = "Press 1 for English, press 2 for Arabic."
    # Generate TwiML (Twilio Markup Language)
    twiml = f"""<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n    <Response>\n        <Say language=\"en\">{prompt}</Say>\n        <Gather action=\"/gather_input\"  timeout=\"5\"  numDigits=\"1\">\n        </Gather>\n    </Response>\n    """
    return Response(content=twiml, media_type="text/xml")

@app.post("/gather_input")
async def gather_input_endpoint(request: Request):
    """
    This endpoint handles the input from the caller.
    """
    form_data = await request.form()
    digit_pressed = form_data.get("Digits")

    if digit_pressed == "1":
        # Route to English
        twiml = generate_ai_response(language="en")
    elif digit_pressed == "2":
        # Route to Arabic
        twiml = generate_ai_response(language="ar")
    else:
        # Invalid input
        twiml = f"""<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n            <Response>\n                <Say language=\"en\">Invalid input. Please try again.</Say>\n                <Redirect method=\"POST\" >/twiml</Redirect>\n            </Response>\n            """

    return Response(content=twiml, media_type="text/xml")


# Placeholder function: Replace with your AI interaction
def generate_ai_response(language: str) -> str:
    """
    This function will interact with your AI model.
    You will need to implement the logic for:
    1.  Calling the AI model
    2.  Generating the response in the specified language.
    3.  Returning the TwiML to play the response.
    """
    # Example using gTTS.  Replace with your AI model's output.
    if language == "en":
        greeting = "Hello, how can I help you?" #Replace it with AI model generated response
        # Use gTTS to convert the greeting into speech
        # try:
        #     tts = gTTS(text=greeting, lang=language)
        #     # Save the audio to a BytesIO object
        #     mp3_fp = io.BytesIO()
        #     tts.write_to_fp(mp3_fp)
        #     mp3_fp.seek(0)  # rewind to the beginning of the file
        #     # return StreamingResponse(mp3_fp, media_type="audio/mpeg")
        #     # You can return the audio, but the current context does not support it.
        # except Exception as e:
        #     print(f"Error generating voice: {e}")
        #     return f"""<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n                <Response>\n                    <Say language=\"en\">I am sorry, there was an error.</Say>\n                    <Hangup/>\n                </Response>\n                """  # Error handling TwiML
        twiml = f"""<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n                <Response>\n                    <Say language=\"en\">{greeting}</Say>\n                    <Gather action=\"/handle_ai_input\"  timeout=\"10\"  numDigits=\"1\">\n                    </Gather>\n                </Response>\n                """
    elif language == "ar":
        greeting = "مرحبا، كيف يمكنني مساعدتك؟" #Replace it with AI model generated response
        # Use gTTS to convert the greeting into speech
        # try:
        #     tts = gTTS(text=greeting, lang=language)
        #     # Save the audio to a BytesIO object
        #     mp3_fp = io.BytesIO()
        #     tts.write_to_fp(mp3_fp)
        #     mp3_fp.seek(0)  # rewind to the beginning of the file
        #     # return StreamingResponse(mp3_fp, media_type="audio/mpeg")
        #     # You can return the audio, but the current context does not support it.
        # except Exception as e:
        #     print(f"Error generating voice: {e}")
        #     return f"""<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n                <Response>\n                    <Say language=\"en\">I am sorry, there was an error.</Say>\n                    <Hangup/>\n                </Response>\n                """  # Error handling TwiML
        twiml = f"""<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n                <Response>\n                    <Say language=\"ar\">{greeting}</Say>\n                    <Gather action=\"/handle_ai_input\"  timeout=\"10\"  numDigits=\"1\">\n                    </Gather>\n                </Response>\n                """
    else:
        twiml = f"""<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n            <Response>\n                <Say language=\"en\">Invalid input. Please try again.</Say>\n                <Redirect method=\"POST\" >/twiml</Redirect>\n            </Response>\n            """
    return twiml
