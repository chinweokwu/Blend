from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import json
import asyncio
import re

app = FastAPI()

# Add CORS middleware to allow cross-origin requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins; replace with specific origins in production
    allow_credentials=True,
    allow_methods=["POST"],  # Restrict to POST for the /chat/poll endpoint
    allow_headers=["Content-Type", "Accept"],  # Allow headers used by the frontend
)

# Define the request model to accept user_id and message from the frontend
class ChatRequest(BaseModel):
    user_id: str
    message: str

async def stream_response(request: ChatRequest):
    """
    Generator function to stream RCA data or a clarification message in NDJSON format, synchronized with frontend expectations.
    Validates the request message for a valid site ID and yields chunks with a delay to simulate real-time streaming.
    """
    # Validate the request message to extract a site ID
    site_id_pattern = r'[A-Z]{1,2}\d{4}'
    site_id_match = re.search(site_id_pattern, request.message)
    
    if not site_id_match:
        # Stream a clarification message instead of an error
        clarification_message = """Please provide a valid site ID in the format [A-Z]{1,2}\\d{4} (e.g., T1234 or AB1234) to retrieve the RCA analysis. For example, you can say: "Show me the RCA for site T1234"."""
        yield json.dumps({"content": clarification_message}) + "\n"
        return
    
    site_id = site_id_match.group(0)

    # Define the data chunks dynamically based on the site ID
    tool_dict = {
        "tool_name": "get_site_rca",
        "tool_args": {
            "site_id": site_id
        }
    }

    data_chunks = [
        f"<think>Received a request for the RCA of site {site_id}. Validating the site ID format... The ID {site_id} matches the required pattern. I'll use the get_site_rca tool to fetch the RCA data. No additional parameters are provided, so I'll proceed with the default query for this site.</think>",
        f"<think>Preparing to call get_site_rca with site_id={site_id}. The response should include incident details, RCA findings, and any associated topology data. I'll format the output in a clear, user-friendly way with bullet points and include the Base64 topology string as instructed.</think>",
        "```json\n" + json.dumps(tool_dict, indent=2) + "\n```",
        f"<think>Got the RCA data for site {site_id}. The diagnostic report indicates a power-related issue. Key findings include a voltage anomaly and a low battery voltage alarm. The assessment points to a passive outage, requiring escalation to the Towerco team. I'll structure the response with incident details, RCA findings, and topology data, ensuring clarity and no unnecessary jargon.</think>",
        f"<think>Verifying the topology data... It’s provided in Base64 format, as expected. I'll include it directly in the response without modification. Adding a prompt for follow-up actions, such as notifying the Towerco team, to align with user needs.</think>",
        f"""Here's the RCA analysis for **Site {site_id}** based on the retrieved data:

---

### **Incident Details**
- **Incident Ticket ID**: `INC-20250819-00009128`
- **Fault Last Occurred**: `2025-08-19 14:27:22`
- **Primary Alarm**: `CSL Fault` (Alarm ID: `761917841`)

---

### **Root Cause Analysis (Pre-RCA)**
1. **Power Voltage Check**  
   - Voltage anomaly detected: **Base Station DC Power Supply Abnormal**  
   - Alarm triggered at `2025-08-19 14:15:46`.

2. **RMS System Check**  
   - **Battery 1 Low Voltage** alarm detected at `2025-08-19 14:12:57` (Alarm ID: `1735705387`).

3. **Final Assessment**  
   - **Passive outage** confirmed due to power-related alarms.  
   - **Escalation**: Requires immediate attention from the **Towerco team**.

---

### **Site Topology**
The site topology data is provided in Base64 format (decoding required for visualization):  
```
eyJleHBpcmVUaW1lIjoxNzU1ODk3OTU0MDQ4LCJ0ZW1wRmlsZURpciI6Ii90ZW1wL1N5c3RlbS8yMDI1LTA4LTIyLTIwLTI1LTU0L2QzMzk0YzYwLTczMmMtNDQwMC05YjIyLTY0ZjA2ZTE3OGIyMSIsImZpbGVEaXIiOiIvYXBwLW1vZGVsL1F1aWNrX0F1dG9tYXRpb24vcXVpY2tfYXV0b19yb290Y2F1c2VfcG9mX2ZlZWRiYWNrL3NpdGVfdG9wby8zYzQxZGEzYS03NTFmLTExZjAtYjU1Mi0wMjU1YWMxMjAxMmUiLCJzdGF0ZSI6IkVYSVNUSU5HIiwiZmlsZUNoZWNrUnVsZSI6eyJtYXhGaWxlQ291bnQiOjUsIm1heEZpbGVTaXplIjo1MjQyODgwMDAsInBlcm1pc3Npb24iOiJDUlVEIn0sInVzZXJuYW1lIjoiU3lzdGVtIiwic2hhcmUiOmZhbHNlfUBAQDMwMzAzMzFiODMxOTRiOTE1OTBhMWQ2OWZjMzc1MmE1ZTg1Y2QyODZkN2RlZDY3NmQyNDlhM2M1Yzk5OWExMzQ5YzFiOTk=
```

---

---

### **Site Topology**
The site topology data is provided in Base64 format (decoding required for visualization):  
```
eyJleHBpcmVUaW1lIjoxNzU1ODk3OTU0MDQ4LCJ0ZW1wRmlsZURpciI6Ii90ZW1wL1N5c3RlbS8yMDI1LTA4LTIyLTIwLTI1LTU0L2QzMzk0YzYwLTczMmMtNDQwMC05YjIyLTY0ZjA2ZTE3OGIyMSIsImZpbGVEaXIiOiIvYXBwLW1vZGVsL1F1aWNrX0F1dG9tYXRpb24vcXVpY2tfYXV0b19yb290Y2F1c2VfcG9mX2ZlZWRiYWNrL3NpdGVfdG9wby8zYzQxZGEzYS03NTFmLTExZjAtYjU1Mi0wMjU1YWMxMjAxMmUiLCJzdGF0ZSI6IkVYSVNUSU5HIiwiZmlsZUNoZWNrUnVsZSI6eyJtYXhGaWxlQ291bnQiOjUsIm1heEZpbGVTaXplIjo1MjQyODgwMDAsInBlcm1pc3Npb24iOiJDUlVEIn0sInVzZXJuYW1lIjoiU3lzdGVtIiwic2hhcmUiOmZhbHNlfUBAQDMwMzAzMzFiODMxOTRiOTE1OTBhMWQ2OWZjMzc1MmE1ZTg1Y2QyODZkN2RlZDY3NmQyNDlhM2M1Yzk5OWExMzQ5YzFiOTk=
```

---

### **Next Steps**
1. Escalate to the **Towerco team** for power system inspection (battery and DC power supply).  
2. Monitor for recurrence of voltage-related alarms.  
3. Use the topology data to map hardware dependencies if needed.  

Would you like to trigger a notification to the Towerco team?"""
    ]

    for chunk in data_chunks:
        # Wrap each chunk in a JSON object with 'content' key
        payload = {"content": chunk}

        # Yield the chunk as NDJSON (JSON string followed by newline)
        yield json.dumps(payload) + "\n"
        
        # Simulate streaming delay to align with frontend expectations
        await asyncio.sleep(0.5)

@app.post("/chat/poll")
async def chat_poll(request: ChatRequest):
    """
    POST endpoint to accept user_id and message from the frontend and stream RCA data or a clarification message in NDJSON format.
    Synchronized with the frontend's sendMessage function expectations, with CORS support.
    """
    # Ensure the request matches the frontend's expected format
    if not request.user_id or not request.message:
        raise HTTPException(status_code=400, detail="Invalid request: user_id and message are required")

    return StreamingResponse(
        stream_response(request),
        media_type="application/x-ndjson",
        headers={"Content-Type": "application/x-ndjson"}
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)