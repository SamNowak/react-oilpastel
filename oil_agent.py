""""
ReActish Oil painting
Create more detailed and layered oil painting from AI

Idea: is to use the ReACT framework, but creating a different layer of the art to be on.

For example: Create background darkness (layer 1) -> create the background details (layer 2) -> adding lighting to the background -> layer on trees -> ... -> river
Note that the layers are going to be more general and the queries is to add details to the different layers (more like a template to edit>)

I think this is using a orchestrator-worker framework:
Lets break this down relating to the Orchestrator-worker from [text](https://docs.langchain.com/oss/python/langgraph/workflows-agents).
 One problem with the works is that they are called in parrel, the layering idea only works sequentually so what if we do a Orchestrator to seperate our ideas into the different generator layers/nodes then pass then sequentially attached with evaluator (making sure that the image make sense and the layer/node generator the layer correctly)

 First: get the state, how to get image
 second: set up orchestrator with the to create layers(so list[optional[string]]? since we need to pass them later on)
 third: create

"""

from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from IPython.display import Image, display
from typing import Annotated, List
from langgraph.types import Send
from pydantic import BaseModel, Field
from langchain_core.messages import SystemMessage, HumanMessage
import operator


#Shema for structured output to 
#do to is work on the structured Section for the 
class Layer(BaseModel):
     name: str = Field(
          description="Name for this Layer of the report.",
     )
     description: str = Field(
          description="Brief overview of what the layer should work on in relation to the photo and other layers." \
          "Also the techniques that should be used for the creating the layer."
     )
     img_layer: str


class Layers(BaseModel):
     layers: List[Layer] = Field(
          description="Layers of the report with image."
     )

planner = llm.with_structured_output(Layers)

# Graph state
class State(TypedDict):
     #user descriptiong of what the photo should be
     picture_description: str

     #each layers report
     layers: list[Layer]

     #completed layers
     completed_layers: Annotated[list, operator.add]

     final_report: str
     final_image: str

#worker sate
class WorkerState(TypedDict):
     section: Layer
     completed_sections: Annotated[list, operator.add]
     

# Nodes
def orchestator(state: State):
     """Orchestrator that generates a plan for each layer
        based off the template of each layer and the description of the photo."""

     #generate queries
     report_layers = planner.invoke(
          [
               SystemMessage(content="Generate a plan to build the image by layers starting with background to foreground."),
               HumanMessage(content=f"The image we want to make is: {state['topic']}"),
          ]
     )

     return {"layers": report_layers.layers}
     