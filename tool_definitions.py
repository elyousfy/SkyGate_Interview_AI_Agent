##########################################################################################
#                               tool definitions                                         #
##########################################################################################

tool_definition = [
    {
        "type" : "function",
        "function" : {
            "name" : "read",
            "description": "read an excel file of type .xlsx and return a summary of the information about it",
            "parameters" : {
                "type" : "object",
                "properties": {
                    "df_path": {
                        "type" : "string",
                        "description" : "the path to the excel file"
                    },
                    "switch": {
                        "type" : "boolean",
                        "description" : """ NEVER set switch=True in the read tool without explicit user confirmation. 
                                            If a file is already loaded and the user asks to work with data from a different file, 
                                            ask the user first: "You currently have [current file] loaded. Do you want to switch to [new file]?"
                                            Only call read with switch=True AFTER the user explicitly says yes."""
                    }
                },
                "required": ["df_path"]
            }
        }
    },
    
    {
        "type" : "function",
        "function" : {
            "name" : "query",
            "description": """Filter rows from the dataframe using a pandas query string. 
                              Use ONLY for filtering rows by conditions. 
                              Example: \"City == 'New York'\" or \"Price > 500000\".
                              "For columns with spaces use backticks: `Budget Allocated` > 10000" 
                              """,
            "parameters" : {
                "type" : "object",
                "properties": {
                    "query_condition": {
                        "type" : "string",
                        "description" : "the query condition to be applied on the dataframe"
                    }
                },
                "required": ["query_condition"]
            }
        }
    },
    {
        "type" : "function",
        "function" : {
            "name" : "insert",
            "description": "insert a new row to the dataframe",
            "parameters" : {
                "type" : "object",
                "properties": {
                    "new_row": {
                        "type" : "object",
                        "description" : "the new row to be inserted"
                    }
                },
                "required": ["new_row"]
            }
        }
    },
    {
        "type" : "function",
        "function" : {
            "name" : "modify",
            "description": "modify a cell in the dataframe",
            "parameters" : {
                "type" : "object",
                "properties": {
                    "row_index": {
                        "type" : "integer",
                        "description" : "the index of the row to be modified"
                    },
                    "column": {
                        "type" : "string",
                        "description" : "column of value to be modified"
                    },
                    "new_value": {
                        "type" : "string",
                        "description" : "the new value to replace the old value in the dataframe, can be number, string or date "
                    }
                },
                "required": ["row_index","column","new_value"]
            }
        }
    },
    {
        "type" : "function",
        "function" : {
            "name" : "delete",
            "description": "delete a row OR a column from the dataframe. Provide EITHER index OR column, never both.",
            "parameters" : {
                "type" : "object",
                "properties": {
                    "index": {
                        "type" : "integer",
                        "description" : "the index of the row to be deleted"
                    },
                    "column": {
                        "type" : "string",
                        "description" : "column to be deleted"
                    }
                },
            }
        }
    },
    {
        "type" : "function",
        "function" : {
            "name" : "save_as",
            "description": """save the dataframe as an excel file, if the user says i want to save the file as a certain name, 
                              name it as the user requests, dont leave whitespaces between words, else, use the old file name 
                              and add modified at the end""",
            "parameters" : {
                "type" : "object",
                "properties": {
                    "name": {
                        "type" : "string",
                        "description" : "if the user explicitly mentions a new name when for the file it is inserted here"
                    }
                },
            }
        }
    },
    
    
]