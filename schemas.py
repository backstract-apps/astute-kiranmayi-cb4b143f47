from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class AppUserAnalytics(BaseModel):
    id: int
    session_id: str
    action: str
    version: Optional[str]=None
    timestamp: Any
    user_agent: Optional[str]=None
    locale: Optional[str]=None
    location: Optional[str]=None
    referrer: Optional[str]=None
    pathname: Optional[str]=None
    href: Optional[str]=None
    created_at: Any


class ReadAppUserAnalytics(BaseModel):
    id: int
    session_id: str
    action: str
    version: Optional[str]=None
    timestamp: Any
    user_agent: Optional[str]=None
    locale: Optional[str]=None
    location: Optional[str]=None
    referrer: Optional[str]=None
    pathname: Optional[str]=None
    href: Optional[str]=None
    created_at: Any
    class Config:
        from_attributes = True


class ClickEvents(BaseModel):
    id: int
    link_id: int
    clicked_at_dt: str


class ReadClickEvents(BaseModel):
    id: int
    link_id: int
    clicked_at_dt: str
    class Config:
        from_attributes = True


class Links(BaseModel):
    id: int
    user_id: int
    title: str
    url: str
    sort_order: int
    is_active: int
    click_count: int
    created_at_dt: Optional[str]=None


class ReadLinks(BaseModel):
    id: int
    user_id: int
    title: str
    url: str
    sort_order: int
    is_active: int
    click_count: int
    created_at_dt: Optional[str]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    id: int
    user_id: int
    display_name: str
    bio: Optional[str]=None
    avatar_url: Optional[str]=None
    youtube_url: Optional[str]=None
    username: str


class ReadProfiles(BaseModel):
    id: int
    user_id: int
    display_name: str
    bio: Optional[str]=None
    avatar_url: Optional[str]=None
    youtube_url: Optional[str]=None
    username: str
    class Config:
        from_attributes = True


class Users(BaseModel):
    id: int
    email: str
    password: str
    created_at: Optional[str]=None


class ReadUsers(BaseModel):
    id: int
    email: str
    password: str
    created_at: Optional[str]=None
    class Config:
        from_attributes = True




class PostProfiles(BaseModel):
    id: int = Field(...)
    user_id: int = Field(...)
    display_name: str = Field(..., max_length=100)
    bio: Optional[str]=None
    avatar_url: Optional[str]=None
    youtube_url: Optional[str]=None
    username: str = Field(..., max_length=50)

    class Config:
        from_attributes = True



class PostClickEvents(BaseModel):
    id: int = Field(...)
    link_id: int = Field(...)
    clicked_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutClickEventsId(BaseModel):
    id: int = Field(...)
    link_id: int = Field(...)
    clicked_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostAppUserAnalytics(BaseModel):
    id: Union[int, float] = Field(...)
    session_id: str = Field(..., max_length=100)
    action: str = Field(..., max_length=100)
    version: Optional[str]=None
    timestamp: str = Field(..., max_length=100)
    user_agent: Optional[str]=None
    locale: Optional[str]=None
    location: Optional[str]=None
    referrer: Optional[str]=None
    pathname: Optional[str]=None
    href: Optional[str]=None
    created_at: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutAppUserAnalyticsId(BaseModel):
    id: Union[int, float] = Field(...)
    session_id: str = Field(..., max_length=100)
    action: str = Field(..., max_length=100)
    version: Optional[str]=None
    timestamp: str = Field(..., max_length=100)
    user_agent: Optional[str]=None
    locale: Optional[str]=None
    location: Optional[str]=None
    referrer: Optional[str]=None
    pathname: Optional[str]=None
    href: Optional[str]=None
    created_at: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    display_name: str = Field(..., max_length=100)
    bio: Optional[str]=None
    avatar_url: Optional[str]=None
    youtube_url: Optional[str]=None
    username: str = Field(..., max_length=50)

    class Config:
        from_attributes = True



class PostLinks(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    title: str = Field(..., max_length=100)
    url: str = Field(..., max_length=100)
    sort_order: Union[int, float] = Field(...)
    is_active: Union[int, float] = Field(...)
    click_count: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLinksId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    title: str = Field(..., max_length=100)
    url: str = Field(..., max_length=100)
    sort_order: Union[int, float] = Field(...)
    is_active: Union[int, float] = Field(...)
    click_count: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    id: Union[int, float] = Field(...)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetClickEventsIdQueryParams(BaseModel):
    """Query parameter validation for get_click_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteClickEventsIdQueryParams(BaseModel):
    """Query parameter validation for delete_click_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAppUserAnalyticsIdQueryParams(BaseModel):
    """Query parameter validation for get_app_user_analytics_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAppUserAnalyticsIdQueryParams(BaseModel):
    """Query parameter validation for delete_app_user_analytics_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLinksIdQueryParams(BaseModel):
    """Query parameter validation for get_links_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLinksIdQueryParams(BaseModel):
    """Query parameter validation for delete_links_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
