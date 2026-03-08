from fastapi import FastAPI, HTTPException #type:ignore
from pydantic import BaseModel, Field #type:ignore
from agent import app as agent_app #type:ignore

app  = FastAPI(title = 'Utility water dispatch')

class SensorPayload(BaseModel):
    zone_id: str  =Field(..., description = "The municipal zone identifier (e.g., 'Zone-A')")
    water_pressure_psi: float  =Field(..., description = 'Current water pressure in PSI')
    flow_rate_gpm: float = Field(..., description = 'Current flow rate in Gallons Per Minute')
    status: str  =Field(default="active", description="Sensor operational status")

class DispatchResult(BaseModel):
    zone_id: str
    anomaly_detected: bool
    ai_recommendation: str

@app.post('/analyze-telemetry', response_model =DispatchResult )
async def analyze_telemetry(payload: SensorPayload ):
    print(f"\n[SERVER LOG] Received data for {payload.zone_id}")
    print(f"[SERVER LOG] Pressure: {payload.water_pressure_psi} PSI | Flow: {payload.flow_rate_gpm} GPM")
    
    income_request = {
        'zone_id': payload.zone_id ,
        'pressure': payload.water_pressure_psi,
        'flow_rate':payload.flow_rate_gpm,
        'anomaly_detected': False,      
        'anomaly_type': 'None',          
        'dispatch_plan': ''
    } 

    workflow = agent_app.invoke(income_request)


    return DispatchResult(zone_id =workflow['zone_id'], anomaly_detected = workflow['anomaly_detected'], ai_recommendation = workflow['dispatch_plan'])






