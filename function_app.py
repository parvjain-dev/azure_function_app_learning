import azure.functions as func # The Azure library
import logging # For printing messages to the console

# This 'app' object is the manager of your Function App
app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)

# This label (decorator) tells Azure: "Make this function accessible via a URL"
@app.route(route="hello_world")
def my_first_function(req: func.HttpRequest) -> func.HttpResponse:
    logging.info('Python HTTP trigger function processed a request.')

    # Logic: Get the 'name' from the URL
    name = req.params.get('name')

    if name:
        return func.HttpResponse(f"Success! Welcome to Azure, {name}.")
    else:
        return func.HttpResponse(
             "Function worked, but try adding '?name=YourName' to the end of the URL.",
             status_code=200
        )

