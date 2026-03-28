🏥 Smart Health Insurance Premium PredictorAn End-to-End Machine Learning project that predicts annual health insurance premiums based on individual health and demographic factors.Live Demo: [Insert Your Streamlit Link Here]
📌 Project OverviewInsurance companies often use manual or outdated methods to calculate premiums. This project automates the process using a Random Forest Regressor model trained on historical medical cost data. It provides an instant, data-driven estimate for users.Key Features:Interactive UI: Built with Streamlit for a seamless user experience.Real-time Prediction: Instant premium calculation based on 6+ parameters.Health Insights: Dynamic tips based on user input (e.g., smoking habits).High Accuracy: Optimized model with an $R^2$ Score of 94%.
📊 Dataset InformationThe model is trained on the Medical Cost Personal Dataset which includes:Age: Age of primary beneficiary.BMI: Body mass index ($kg / m^2$).Children: Number of dependents.Smoker: Smoking status (Yes/No).Region: Beneficiary's residential area in the US.Charges: Individual medical costs billed by health insurance (Target Variable).
🛠️ Tech StackLanguage: Python 3.8+Libraries: Pandas, NumPy, Scikit-LearnVisualization: Matplotlib, SeabornDeployment: Streamlit Cloud / RenderModel Serialization: Pickle
🚀 Installation & SetupClone the repository:
git clone https://github.com/your-username/health-insurance-predictor.git
cd health-insurance-predictor
Install dependencies:
pip install -r requirements.txt
Train the model (Optional):
python train_model.py
Run the App:Bashstreamlit run app.py
📈 Model PerformanceModelR2 ScoreMean Absolute Error (MAE)Linear Regression75.1%$4,181Random Forest94.2%**$2,450**XGBoost91.5%$2,700
👤 AuthorYour Name [LinkedIn Profile Link] | [Portfolio Link]