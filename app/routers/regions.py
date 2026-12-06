from typing import List
import uuid
import logging

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from sqlmodel import Session, select

from app.logging_config import LOGGER_NAME
from app.db.database import get_db_interface, Region


class CreateRegionRequest(BaseModel):
    name: str
    country_id: str | None
    description: str | None


ROUTER = APIRouter(
    prefix="/regions",
    tags=["regions"]
)

@ROUTER.get("/", status_code=200)
def get_regions(name: str | None = None) -> List[Region]:
    regions: List[Region] = []
    with Session(get_db_interface().engine) as session:
        stmt = select(Region)
        if name:
            stmt = stmt.where(Region.name.ilike(f"%{name}%"))
        regions = session.exec(stmt).all()
    return regions


@ROUTER.get("/{region_id}", status_code=200)
def get_region(region_id: str) -> Region:
    with Session(get_db_interface().engine) as session:
        stmt = select(Region).where(Region.region_id == region_id)
        region = session.exec(stmt).one_or_none()
    if region is None:
        raise HTTPException(status_code=404, detail="Region not found")
    return region


@ROUTER.post("/", status_code=201)
def create_region(region: CreateRegionRequest) -> str:
    regions: List[Region] = []
    with Session(get_db_interface().engine) as session:
        stmt = select(Region)
        stmt = stmt.where(Region.name == region.name)
        regions = session.exec(stmt).all()
    if len(regions) > 0:
        return regions[0].region_id

    region_obj = Region(
        region_id=str(uuid.uuid4()),
        name=region.name,
        country_id=region.country_id,
        description=region.description
    )
    try:
        with Session(get_db_interface().engine) as session:
            session.add(region_obj)
            session.commit()
            session.refresh(region_obj)
    except Exception as exc:
        logger = logging.getLogger(LOGGER_NAME)
        logger.error(f"Error creating region entry: {exc}")
        raise HTTPException(status_code=500, detail="An error occurred while creating the region entry.")
    return region_obj.region_id


@ROUTER.delete("/{region_id}", status_code=204)
def delete_region(region_id: str) -> None:
    with Session(get_db_interface().engine) as session:
        region = session.get(Region, region_id)
        if region is None:
            raise HTTPException(status_code=404, detail="Region not found")
        session.delete(region)
        session.commit()
