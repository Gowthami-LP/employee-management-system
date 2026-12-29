from datetime import date
from enum import Enum

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr, Field

app = FastAPI(
    title="Facebook Profile API",
    description="API for creating user profiles",
    version="1.0.0",
)


class Gender(str, Enum):
    male = "Male"
    female = "Female"
    other = "Other"
    prefer_not_to_say = "Prefer not to say"


class Profile(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    avatar: str | None = None
    dob: date
    email: EmailStr
    phone: str = Field(min_length=7, max_length=20)
    country: str
    city: str
    gender: Gender


@app.post("/profiles")
def create_profile(profile: Profile) -> dict[str, object]:
    today = date.today()
    age = today.year - profile.dob.year

    if (today.month, today.day) < (profile.dob.month, profile.dob.day):
        age -= 1

    if age < 0 or age > 120:
        raise HTTPException(status_code=422, detail="Invalid date of birth")

    new_profile = {
        "name": profile.name,
        "avatar": profile.avatar,
        "age": age,
        "dob": profile.dob,
        "email": profile.email,
        "phone": profile.phone,
        "country": profile.country,
        "city": profile.city,
        "gender": profile.gender,
    }

    return {
        "message": "Profile created successfully",
        "profile": new_profile,
    }


@app.get("/")
def home() -> dict[str, str]:
    return {
        "message": "Welcome to Facebook Profile API",
        "docs": "/docs",
    }
