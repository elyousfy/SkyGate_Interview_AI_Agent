# Imports
import pandas as pd
import os


#####################################################################################################
#                                            tools                                                  #
#####################################################################################################

# We build the tools to be used by our AI assistant using the class below:
class AI_Assistant_tools:
    def __init__(self) -> None:
        self.df = None
        self.df_path = None
        self.available_files = [f for f in os.listdir(".") if f.endswith(".xlsx")]
       
        
    
    def read(self,df_path,switch=False)-> str:
        
        
        if self.df_path is not None and self.df_path != df_path and switch is False:
            return f"'{self.df_path}' is already loaded. to switch to '{df_path}', make sure switch is True"
        
        self.df_path=df_path
        self.df = pd.read_excel(df_path)
        
        summary = f"""File loaded: {df_path}
                    rows    = {len(self.df)}
                    columns = {len(self.df.columns)}
                    column names = {self.df.columns}
                    
                    """
        
        
        return summary
    
    def query(self,query_condition:str) ->str:
        
        if self.df is None:
            return "file not loaded, please load a file first"
        
        try:
            result = self.df.query(query_condition)
            total = len(result)
            preview = result.head(10).to_string()
            return f"Found {total} matching rows. Showing first 10:\n{preview}"
        
        except Exception as e:
            return f"Query failed: {str(e)}"
    
    def insert(self,new_row)->str:
        
        if self.df is None:
            return "file not loaded, please load a file first"
        
        
        extra = set(new_row.keys()) - set(self.df.columns) # to prevent the LLM from adding imaginary columns 
        if extra:
            return f"Unknown columns: {extra}. Valid: {list(self.df.columns)}"
        
        self.df=pd.concat([self.df,pd.DataFrame([new_row])],ignore_index=True)
        
        
        
        summary = f" {new_row} has been added.  File now has {len(self.df)} rows"
        
        self.save_as()
        
        return summary
    
    def modify(self,row_index,column,new_value)->str:
        
        if self.df is None:
            return "file not loaded, please load a file first"
        
        if column not in self.df.columns:
            return f"Column '{column}' doesn't exist. Available: {list(self.df.columns)}"
        if row_index not in self.df.index:
            return f"Row {row_index} doesn't exist. Valid range: 0 to {len(self.df)-1}"
        # convert to correct type based on column dtype
        col_dtype = self.df[column].dtype
        try:
            if col_dtype == 'int64':
                new_value = int(new_value)
            elif col_dtype == 'float64':
                new_value = float(new_value)
        except ValueError:
            pass
        
         # guard condition if a row isnt with range if LLM didnt detect it
        if row_index not in self.df.index:
            return f"Row {row_index} does not exist. Valid range: 0 to {len(self.df)-1}."
        
        
        self.df.loc[row_index,column]=new_value
        
        summary = f"Row {row_index}, column '{column}' updated to '{new_value}'."
        self.save_as()
        
        
        return summary
    

    def delete(self,index:int = None, column:str = None)->str:
        
        if self.df is None:
            return "file not loaded, please load a file first"
        
        if column and index is not None:
            summary = "Please enter a value for index OR Column not both"
        elif column:
            if column not in self.df.columns:
                return f"Column '{column}' doesn't exist. Available: {list(self.df.columns)}"
            
            self.df=self.df.drop(columns=column)
            summary = f"Column : {column} has been deleted"
            
            self.save_as()
        elif index is not None: # check if the LLM returned an input 
            if index not in self.df.index:
                return f"Error: index {index} does not exist"


            row_content = self.df.loc[index].to_dict()

            self.df = self.df.drop(index=index)
            self.save_as()

            return f"Row {index} deleted: {row_content}"
            
            self.save_as()
        else:
            summary="please enter a value for index or column"
            
          
        return summary
    
    def save_as(self,name=None):
        if self.df is None:
            return "file not loaded, please load a file first"
        
        if name:
             # remove .xlsx if user already included it
            name = name.replace(".xlsx", "")
            path = f"{name}.xlsx"
        else:
            base = os.path.splitext(self.df_path)[0]
            path = f"{base}_modified.xlsx"
        
        self.df.to_excel(path,index=False)
        
        return f"Saved to {path}"
  