from flask import Blueprint, request, g
from modules.collection import collection_controller
from middlewares import auth_middleware

collection_routes = Blueprint("collection", __name__, url_prefix="/collection")


@collection_routes.get("/me")
@auth_middleware.auth()
def get_my_collection():
    return collection_controller.get_my_collection(g.user_id)


@collection_routes.get("/user/<int:user_id>")
def get_public_collection(user_id):
    return collection_controller.get_public_collection(user_id)


@collection_routes.post("")
@auth_middleware.auth()
def add_to_collection():
    data = request.get_json(silent=True) or {}
    return collection_controller.add_to_collection(
        g.user_id, data.get("game_id"), data.get("status")
    )


@collection_routes.patch("/<int:game_id>")
@collection_routes.put("/<int:game_id>")
@auth_middleware.auth()
def update_status(game_id):
    data = request.get_json(silent=True) or {}
    return collection_controller.update_status(g.user_id, game_id, data.get("status"))


@collection_routes.delete("/<int:game_id>")
@auth_middleware.auth()
def remove_from_collection(game_id):
    return collection_controller.remove_from_collection(g.user_id, game_id)
