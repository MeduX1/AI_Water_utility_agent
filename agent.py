import ollama #type:ignore
from langgraph.graph import StateGraph, END  #type:ignore
from typing import TypedDict

class AgentState(TypedDict):
    zone_id: str
    pressure: float
    flow_rate: float
    anomaly_detected: bool
    anomaly_type: str
    dispatch_plan: str

def detect_anomaly(state: AgentState):
    
    print(f"[AGENT LOG] Analyzing telemetry for {state['zone_id']}...")
    pressure = state['pressure']
    flow_rate = state['flow_rate']

    if pressure < 30 and flow_rate > 150 :
        return {'anomaly_detected': True, 'anomaly_type':'anomaly_type": "Critical Pipe Burst / Major Leak'}
    elif pressure > 100:
         return {"anomaly_detected": True, "anomaly_type": "High Pressure Valve Failure"}
    else:
        return {'anomaly_detected':False, "anomaly_type": "None", "dispatch_plan": "System Normal. No action required." }

def generate_dispatch(state: AgentState):
    print("[AGENT LOG] Anomaly detected! Generating dispatch plan...")

    prompt = f"""
    You are an AI Dispatcher for a municipal water utility.
    An Anomaly has been detected  at {state['zone_id']}.
    Anomaly type is {state['anomaly_type']}.
    Current Pressure {state['pressure']} PSI.
    Current Flow Rate {state['flow_rate']} GPM.
    Write a brief 3 step emergency plan for the emergency crew.
    Be concise and Professional
    """

    response = ollama.chat(model = 'llama3.2:latest', messages = [{'role':'user', 'content':prompt}])
    plan = response['message']['content']

    return {'dispatch_plan':plan}

def routing_inspection(state: AgentState):
    if state['anomaly_detected']:
        return 'generate_displatch'
    else:
        END

workflow  = StateGraph(AgentState)
workflow.add_node('detector',detect_anomaly)
workflow.add_node('dispatcher',generate_dispatch)

workflow.set_entry_point('detector')

workflow.add_conditional_edges(
    'detector',
    routing_inspection,
    {
        'generate_displatch':'dispatcher',
        END: END
    }

)
workflow.add_edge('dispatcher', END)
app = workflow.compile()
