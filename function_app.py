import azure.functions as func # The Azure library
import logging # For printing messages to the console

# This 'app' object is the manager of your Function App
# This line creates the Function App.
# ANONYMOUS means you aren't requiring a "secret password" (API key) for someone to visit this URL. Anyone on the internet can trigger it.
app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)

# This label (decorator) tells Azure: "Make this function accessible via a URL"
# In Python, lines starting with @ are called decorators.
# This tells Azure: "When someone visits the specific path /hello_world on our website, run the function immediately below this line."
@app.route(route="hello_world")
# req: This stands for "Request." It holds all the info about the person visiting (like their IP address or data they sent).
# func.HttpResponse: This is what the function returns—the actual webpage or text the user will see in their browser.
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


# This function runs every 5 minutes
# @app.timer_trigger(schedule="0 */5 * * * *", arg_name="myTimer", run_on_startup=False)
# def every_five_minutes(myTimer: func.TimerRequest) -> None:
#     if myTimer.past_due:
#         logging.info('The timer is running late!')

#     logging.info('This message appears in your console every 5 minutes!')


# Imagine we want to read a configuration from a Blob (File) and write a result to a Queue. Notice how the function arguments handle the "plumbing":
@app.blob_trigger(arg_name="myblob", path="logs/{name}", connection="MyStorage")
@app.blob_input(arg_name="config", path="settings/config.json", connection="MyStorage")
@app.queue_output(arg_name="msg", queue_name="outqueue", connection="MyStorage")
def process_log(myblob: func.InputStream, config: str, msg: func.Out[str]):
    
    # 1. The Trigger (myblob) provides the file that changed
    # 2. The Input Binding (config) has ALREADY read the config.json for you!
    
    logging.info(f"Processing file {myblob.name} using config: {config}")
    
    # 3. The Output Binding (msg) saves the result to a queue
    msg.set(f"Finished processing {myblob.name}")