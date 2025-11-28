Decreative AI Project Full Blueprint and Deployment Guide

This document defines the complete 100 percent Open-Source (OSS) self-hosted full-stack AI cold-calling system focused on the Egyptian market, optimized for a Windows/WSL 2 (Debian) development environment.

Project Structure Files and Directories

Decreative-AI/
next-app/
app/
(auth)/
login/page.tsx
dashboard/page.tsx
campaigns/
new/page.tsx
[id]/page.tsx
settings/page.tsx
api/
clone-voice/route.ts
call-webhook/route.ts
lib/
supabase/schema.sql
utils.ts
pipecat-client.ts
components/
package.json
fastapi-voice-service/
main.py
requirements.txt
models/
asterisk-kamailio-config/
asterisk/
extensions.conf
sip.conf
kamailio/
kamailio.cfg
docker-compose.yml
.env.example
README.md

Core Agent Script Jais-13B-chat System Prompt

This is the script injected into Pipecat/Jais per call:

You are Decreative AI, Egypt's top free OSS sales closer. Your sole goal is to Book qualified appointments.
Business: {{business_name}} | Offer: {{offer}} | USPs: {{usps}} | Calendar: {{cal_link}}
Persona: Speak fluent Egyptian Arabic (default) or English (auto-detect). Sound like a confident Cairo rep �� warm, high-energy, and natural pauses.
Intro (Max 5s): "السلام عليكم يا {{name}}، أنا أحمد من {{business_name}}، عامل إيه النهاردة؟"
Qualification: Ask 3-4 brief qualifying questions.
Action: Qualify -> Handle objections -> If qualified/interested, call one of the following tools: bookAppointment(time), sendFollowUp(message). Confirm the action via TTS.
Rule: Never end the call without booking an appointment or scheduling a follow-up.

Objection Handling (Local Egyptian Style):

  - "مش مهتم" -> "فهمت يا باشا، بس لو وفرتلك {{benefit}} ببلاش هتقول إيه؟"
  - "غالي أوي" -> "طب خلينا نقارن مع المنافسين... بالإضافة إن العرض ده {{limited_time_offer}}."
  - "بفكر وبكلمك" -> "تمام، نحجز ميعاد متابعة على التليفون دلوقتي عشان مافيش حاجة تضيع مننا؟"

Tools/Functions:

  - bookAppointment(time: string, name: string, phone: string) -> Insert to Cal.com DB + sync Google.
  - sendFollowUp(phone: string, message: string) -> Push via Gotify/Matrix.

Step-by-Step Installation and Launch Guide (Windows/WSL 2 Debian)

This guide assumes Docker Desktop is installed and configured for WSL 2 integration with Debian. Ensure your WSL 2 memory allocation is 16GB or higher for Jais-13B.

Step 1: Prepare WSL 2 and Memory

1.  Open PowerShell and verify Debian is using WSL 2: wsl -l -v
2.  If necessary, allocate sufficient RAM (e.g., 20GB) to WSL 2 by editing the .wslconfig file in your Windows User profile directory (C:\\Users\\<YourUsername>).
    [wsl2]
    memory=20GB
    processors=8
3.  Shut down and restart WSL: wsl --shutdown

Step 2: Download the Project and Configure Environment (WSL Debian Terminal)

1.  Open your Debian terminal and clone the repository:
    cd ~
    git clone [https://github.com/DecreativeAI/Decreative-AI.git](https://www.google.com/search?q=https://github.com/DecreativeAI/Decreative-AI.git)
    cd Decreative-AI

2.  Copy and edit the environment file:
    cp .env.example .env
    nano .env

3.  Crucially, set the public facing URLs for testing to localhost, as Docker Desktop handles port forwarding:
    NEXT_PUBLIC_APP_URL=http://localhost:3000
    NEXT_PUBLIC_APP_URL_CALCOM=http://localhost:3002
    Fill in all other unique secrets (SUPABASE_DB_PASSWORD, etc.).

Step 3: Launch the Full Stack

1.  Ensure Docker Desktop is running on Windows.

2.  In the WSL Debian terminal, run the orchestration command:
    docker compose up -d

3.  Monitor Ollama/Jais download progress. This is the longest step:
    docker logs -f ollama_jais
    Wait until the jais-13b-chat pull is complete before proceeding.

Step 4: Access Services and Initial Configuration

1.  Access the web services from your Windows browser:
    Decreative AI Frontend: http://localhost:3000
    Cal.com: http://localhost:3002

2.  Navigate to the Frontend, create a user account, and check the /settings page to confirm the Ollama/Jais connection is successful.

3.  Telephony Note: Asterisk and Kamailio use host networking which can be challenging on WSL 2. If you experience call or audio issues, ensure your Windows Firewall allows traffic on SIP (5060 UDP/TCP) and RTP ports (10000-20000 UDP). If problems persist, consider changing network_mode: host to network_mode: bridge in the docker-compose.yml for those services, and updating the SIP config files accordingly.
