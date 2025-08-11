from flask import Flask,redirect,url_for
from flask import request
from flask import jsonify
from flask import render_template

from routes.weatherroutes import weather_routes


def app_factory():
    app=Flask(__name__)
    app.register_blueprint(weather_routes, url_prefix='/weather')
    # return app
    @app.route('/')
    def index():
        return redirect(url_for('weather.weather_form'))
    return app
if __name__=="__main__":
    app=app_factory()
    app.run(debug=True)