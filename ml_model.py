# ml_model.py
import pandas as pd
import pandas_ta as ta
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

def create_features(df):
    """Creates features for the ML model."""
    df_copy = df.copy()
    
    # Technical indicators as features
    df_copy.ta.rsi(length=14, append=True)
    df_copy.ta.macd(append=True)
    df_copy['Volume'] = df_copy['Volume']
    
    # Target variable: 1 if next day's close is higher, else 0
    df_copy['Target'] = (df_copy['Close'].shift(-1) > df_copy['Close']).astype(int)
    
    df_copy.dropna(inplace=True)
    
    return df_copy

def train_and_evaluate_model(data):
    """
    Trains a Decision Tree model and evaluates its accuracy.
    
    Args:
        data (pd.DataFrame): The stock data.
        
    Returns:
        tuple: (model, accuracy, prediction_for_tomorrow)
    """
    featured_df = create_features(data)
    
    if len(featured_df) < 2:
        return None, 0, "Not enough data"
        
    features = ['RSI_14', 'MACD_12_26_9', 'Volume']
    X = featured_df[features]
    y = featured_df['Target']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, shuffle=False)
    
    if len(X_train) == 0 or len(X_test) == 0:
        return None, 0, "Not enough data for train/test split"

    model = DecisionTreeClassifier(random_state=42)
    model.fit(X_train, y_train)
    
    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    
    # Predict for the next day using the most recent data
    last_features = X.tail(1)
    next_day_prediction = model.predict(last_features)[0]
    prediction_label = "Up" if next_day_prediction == 1 else "Down"
    
    return model, accuracy, prediction_label