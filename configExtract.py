import json

def process_manifest(manifest_file, output_file):
    """
    Reads the `manifest.json` file, extracts `parameters`, and writes to `zcli.apps.config.json`
    in the specified format.

    :param manifest_file: Path to the manifest.json file
    :param output_file: Path to the output zcli.apps.config.json file
    """
    try:
        # Load the manifest.json file
        with open(manifest_file, 'r') as file:
            manifest_data = json.load(file)

        # Extract and process parameters
        parameters = manifest_data.get("parameters", [])
        formatted_parameters = {param["name"]: param.get("default", "") for param in parameters}

        # Prepare the structure for zcli.apps.config.json
        config_data = {
            "parameters": formatted_parameters
        }

        # Write to zcli.apps.config.json
        with open(output_file, 'w') as file:
            json.dump(config_data, file, indent=4)
        
        print(f"Configuration file '{output_file}' successfully generated!")

    except FileNotFoundError:
        print(f"Error: File '{manifest_file}' not found.")
    except json.JSONDecodeError:
        print(f"Error: Could not decode JSON in '{manifest_file}'. Please check its format.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


# Example Usage
manifest_path = 'manifest.json'        # Path to your manifest.json
output_path = 'zcli.apps.config.json'  # Desired path for the output file

process_manifest(manifest_path, output_path)