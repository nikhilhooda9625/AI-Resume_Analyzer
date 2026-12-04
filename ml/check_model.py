import joblib

metadata = joblib.load('saved_models/model_metadata.pkl')
print('Best Model:', metadata['model_name'])
print('Accuracy:', metadata['accuracy'])
print('\nAll Models and Performance:')
for model, data in metadata['training_history'].items():
    print(f'{model}: {data["accuracy"]:.4f}')
