from flask import Flask, request, render_template

from src.Airbnb.pipelines.Prediction_Pipeline import (
    CustomData,
    PredictPipeline
)

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        try:

            data = CustomData(

                property_type=request.form.get("property_type"),

                room_type=request.form.get("room_type"),

                amenities=request.form.get("amenities", 0),

                accommodates=request.form.get("accommodates", 0),

                bathrooms=request.form.get("bathrooms", 0),

                bed_type=request.form.get("bed_type"),

                cancellation_policy=request.form.get(
                    "cancellation_policy"
                ),

                cleaning_fee=request.form.get(
                    "cleaning_fee"
                ),

                city=request.form.get("city"),

                host_has_profile_pic=request.form.get(
                    "host_has_profile_pic"
                ),

                host_identity_verified=request.form.get(
                    "host_identity_verified"
                ),

                host_response_rate=request.form.get(
                    "host_response_rate",
                    0
                ),

                instant_bookable=request.form.get(
                    "instant_bookable"
                ),

                latitude=request.form.get("latitude", 0),

                longitude=request.form.get("longitude", 0),

                number_of_reviews=request.form.get(
                    "number_of_reviews",
                    0
                ),

                review_scores_rating=request.form.get(
                    "review_scores_rating",
                    0
                ),

                bedrooms=request.form.get("bedrooms", 0),

                beds=request.form.get("beds", 0)
            )

            final_data = data.get_data_as_dataframe()

            print(final_data)

            predict_pipeline = PredictPipeline()

            pred = predict_pipeline.predict(final_data)

            result = round(float(pred[0]), 2)

            return render_template(
                "index.html",
                result=result
            )

        except Exception as e:

            return render_template(
                "index.html",
                result=f"Error: {str(e)}"
            )

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True, port=5000)