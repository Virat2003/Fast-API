from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, model_validator,computed_field
from typing import List , Dict, Optional, Annotated,Literal
from config.city_tier import tier_1_cities,tier_2_cities





class UserInput(BaseModel):
    age:Annotated[int, Field(...,gt=0,description="enter age")]
    weight:Annotated[float,Field(...,gt=0,description="enter weight")]
    height:Annotated[float,Field(...,gt=0,description="enter height")]
    income_lpa:Annotated[float, Field(...,gt=0,description="enter lpa")]
    smoker:Annotated[bool,Field(...,description="is a smoker ?")]
    city:Annotated[str,Field(...,description="enter city")]
    occupation: Annotated[
    Literal[
        'retired',
        'freelancer',
        'student',
        'government_job',
        'business_owner',
        'unemployed',
        'private_job'
    ],
    Field(..., description="enter occupation")
]
    
    @field_validator("city")
    @classmethod
    def normalize_city(cls, v:str) -> str:
        return v.strip().title()
    
    @computed_field
    @property
    def bmi(self) -> float:
        bmi = self.weight / (self.height**2)
        return bmi
    

    @computed_field
    @property
    def lifestyle_risk(self) -> str:
        if self.smoker and self.bmi>30:
            return "high"
        elif self.smoker or self.bmi>27:
            return "medium"
        else:
            return "low"


    @computed_field
    @property
    def age_grouped(self) -> str:
        if self.age < 25:
            return "young"
        elif self.age < 45:
            return "adult"
        elif self.age<60:
            return "middle age"
        else:
            return "senior"
    
        

    @computed_field
    @property
    def city_tier(self) -> str:
        if self.city in tier_1_cities:
            return 1
        elif self.city in tier_2_cities:
            return 2
        else:
            return 3