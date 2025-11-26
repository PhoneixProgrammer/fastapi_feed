from pydantic import BaseModel

class PostCreate(BaseModel):
    title : str
    content : str

#add extra layer of protection
class PostResponse(BaseModel):
    title : str
    content : str