
import { useRef, useState } from "react";
import axios from "axios";
import {
  Activity,
  Apple,
  BarChart3,
  Camera,
  CheckCircle2,
  ChefHat,
  CircleAlert,
  Clock3,
  Flame,
  HeartPulse,
  ImagePlus,
  Leaf,
  LoaderCircle,
  Menu,
  Microscope,
  ScanSearch,
  ShieldAlert,
  Sparkles,
  Upload,
  Utensils,
  X
} from "lucide-react";
import "./App.css";

const API_URL = "http://127.0.0.1:8000";

function App() {
  const fileInputRef = useRef(null);

  const [file, setFile] = useState(null);
  const [preview, setPreview] = useState("");
  const [portion, setPortion] = useState(100);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [dragging, setDragging] = useState(false);
  const [mobileMenu, setMobileMenu] = useState(false);

  function selectFile(selectedFile) {
    if (!selectedFile) return;

    const allowedTypes = ["image/jpeg", "image/png", "image/webp"];

    if (!allowedTypes.includes(selectedFile.type)) {
      setError("Please upload a JPG, PNG or WEBP image.");
      return;
    }

    if (selectedFile.size > 5 * 1024 * 1024) {
      setError("Image size must be smaller than 5 MB.");
      return;
    }

    setFile(selectedFile);
    setPreview(URL.createObjectURL(selectedFile));
    setResult(null);
    setError("");
  }

  function removeImage() {
    if (preview) URL.revokeObjectURL(preview);
    setFile(null);
    setPreview("");
    setResult(null);
    setError("");

    if (fileInputRef.current) {
      fileInputRef.current.value = "";
    }
  }

  async function analyzeFood() {
    if (!file) {
      setError("Please select a food image first.");
      return;
    }

    setLoading(true);
    setError("");
    setResult(null);

    const formData = new FormData();
    formData.append("file", file);
    formData.append("portion_grams", String(portion));

    try {
      const response = await axios.post(
        `${API_URL}/api/v1/food/analyze`,
        formData,
        { timeout: 180000 }
      );

      setResult(response.data);
    } catch (err) {
      const message =
        err.response?.data?.detail ||
        "Unable to analyze the image. Check that the backend is running.";

      setError(
        typeof message === "string"
          ? message
          : "Please check the uploaded image and try again."
      );
    } finally {
      setLoading(false);
    }
  }

  const nutrition = result?.nutrition;
  const recognition = result?.food_recognition;
  const ingredients = result?.ingredient_analysis;

  return (
    <div className="app-shell">
      <aside className={`sidebar ${mobileMenu ? "sidebar-open" : ""}`}>
        <div className="brand">
          <div className="brand-icon"><Leaf size={24} /></div>
          <div>
            <h2>NUTRISCAN<span> AI</span></h2>
            <p>INTELLIGENT NUTRITION</p>
          </div>
          <button className="mobile-close" onClick={() => setMobileMenu(false)}>
            <X size={20} />
          </button>
        </div>

        <div className="nav-label">WORKSPACE</div>
        <nav className="navigation">
          <a className="nav-item active" href="#dashboard" onClick={() => setMobileMenu(false)}>
            <BarChart3 size={19} /> Dashboard
          </a>
          <a className="nav-item" href="#analyzer" onClick={() => setMobileMenu(false)}>
            <ScanSearch size={19} /> Food Analyzer
          </a>
          <a className="nav-item" href="#nutrition" onClick={() => setMobileMenu(false)}>
            <HeartPulse size={19} /> Nutrition Report
          </a>
          <a className="nav-item" href="#ingredients" onClick={() => setMobileMenu(false)}>
            <ChefHat size={19} /> Ingredients
          </a>
        </nav>

        <div className="sidebar-bottom">
          <div className="sidebar-tip">
            <div className="tip-icon"><Sparkles size={18} /></div>
            <h4>Eat smarter every day</h4>
            <p>Understand your food with AI-powered nutrition insights.</p>
          </div>
          <div className="sidebar-footer">
            <span className="online-dot" />
            AI ENGINE CONNECTED
          </div>
          <p className="version">NUTRISCAN AI · VERSION 1.0</p>
        </div>
      </aside>

      <main className="main-content" id="dashboard">
        <header className="topbar">
          <div className="topbar-left">
            <button className="menu-button" onClick={() => setMobileMenu(!mobileMenu)}>
              <Menu size={22} />
            </button>
            <div>
              <p className="breadcrumb">WORKSPACE / OVERVIEW</p>
              <h1>Dashboard</h1>
            </div>
          </div>
          <div className="topbar-right">
            <div className="system-status">
              <span className="online-dot" />
              AI SYSTEM ONLINE
            </div>
            <div className="avatar">N</div>
          </div>
        </header>

        <section className="welcome-section">
          <div>
            <div className="eyebrow"><Sparkles size={15} /> YOUR PERSONAL FOOD INTELLIGENCE</div>
            <h2>Discover what's <span>on your plate.</span></h2>
            <p>Analyze your meals, understand nutrition and make smarter food choices.</p>
          </div>
          <div className="welcome-art"><Apple size={64} strokeWidth={1.2} /></div>
        </section>

        <section className="stats-grid">
          <div className="stat-card">
            <div className="stat-icon green"><ScanSearch size={21} /></div>
            <p>AI ENGINE</p>
            <h3>Food Vision</h3>
            <span className="stat-caption"><span className="online-dot" /> Recognition ready</span>
          </div>
          <div className="stat-card">
            <div className="stat-icon orange"><Flame size={21} /></div>
            <p>ANALYSIS MODE</p>
            <h3>Nutrition AI</h3>
            <span className="stat-caption">Portion-based estimates</span>
          </div>
          <div className="stat-card">
            <div className="stat-icon blue"><Microscope size={21} /></div>
            <p>INGREDIENT ENGINE</p>
            <h3>Smart Insights</h3>
            <span className="stat-caption">Recipe-based suggestions</span>
          </div>
          <div className="stat-card">
            <div className="stat-icon purple"><Activity size={21} /></div>
            <p>PLATFORM STATUS</p>
            <h3>Operational</h3>
            <span className="stat-caption"><span className="online-dot" /> Backend connected</span>
          </div>
        </section>

        <section className="workspace-grid">
          <div className="panel analyzer-panel" id="analyzer">
            <div className="panel-heading">
              <div>
                <div className="section-kicker">AI-POWERED TOOL</div>
                <h3>Food Image Analyzer</h3>
                <p>Upload a meal image to begin your analysis.</p>
              </div>
              <div className="heading-icon"><Camera size={22} /></div>
            </div>

            <input
              ref={fileInputRef}
              type="file"
              accept="image/jpeg,image/png,image/webp"
              hidden
              onChange={(e) => selectFile(e.target.files?.[0])}
            />

            <div
              className={`upload-zone ${dragging ? "dragging" : ""} ${preview ? "has-preview" : ""}`}
              onDragOver={(e) => {
                e.preventDefault();
                setDragging(true);
              }}
              onDragLeave={() => setDragging(false)}
              onDrop={(e) => {
                e.preventDefault();
                setDragging(false);
                selectFile(e.dataTransfer.files?.[0]);
              }}
              onClick={() => !preview && fileInputRef.current?.click()}
              role="button"
              tabIndex={0}
              onKeyDown={(e) => {
                if ((e.key === "Enter" || e.key === " ") && !preview) {
                  fileInputRef.current?.click();
                }
              }}
            >
              {preview ? (
                <>
                  <img src={preview} alt="Selected food" className="image-preview" />
                  <button
                    className="remove-image"
                    onClick={(e) => {
                      e.stopPropagation();
                      removeImage();
                    }}
                    aria-label="Remove image"
                  >
                    <X size={18} />
                  </button>
                  <div className="preview-label"><CheckCircle2 size={15} /> IMAGE READY</div>
                </>
              ) : (
                <div className="upload-placeholder">
                  <div className="upload-icon"><ImagePlus size={29} /></div>
                  <h4>Drop your food image here</h4>
                  <p>or click to browse files</p>
                  <span className="browse-button"><Upload size={15} /> Choose image</span>
                  <small>JPG · PNG · WEBP · MAX 5 MB</small>
                </div>
              )}
            </div>

            <div className="portion-control">
              <div>
                <label htmlFor="portion">PORTION SIZE</label>
                <p>Enter the estimated weight of your meal.</p>
              </div>
              <div className="portion-input">
                <input
                  id="portion"
                  type="number"
                  min="1"
                  max="2000"
                  value={portion}
                  onChange={(e) => setPortion(e.target.value)}
                />
                <span>grams</span>
              </div>
            </div>

            <button
              className="analyze-button"
              onClick={analyzeFood}
              disabled={loading || !file || Number(portion) <= 0 || Number(portion) > 2000}
            >
              {loading ? (
                <><LoaderCircle className="spin" size={19} /> Analyzing your food...</>
              ) : (
                <><Sparkles size={19} /> Analyze my food <span>→</span></>
              )}
            </button>

            {error && (
              <div className="error-message">
                <CircleAlert size={18} /> {error}
              </div>
            )}

            {loading && (
              <p className="loading-note">AI is processing your image. First-time model loading may take longer.</p>
            )}
          </div>

          <div className="panel insights-panel">
            <div className="panel-heading">
              <div>
                <div className="section-kicker">ANALYSIS OUTPUT</div>
                <h3>Your Food Insights</h3>
                <p>Results will appear here after analysis.</p>
              </div>
              <div className="heading-icon"><Activity size={22} /></div>
            </div>

            {result ? (
              <div className="recognition-result">
                <div className="result-food">
                  <div className="food-result-icon"><Utensils size={25} /></div>
                  <div>
                    <span>AI IDENTIFIED FOOD</span>
                    <h2>{recognition?.food_name}</h2>
                  </div>
                  <div className="confidence">
                    <strong>{recognition?.confidence}%</strong>
                    <span>CONFIDENCE</span>
                  </div>
                </div>

                <div className="confidence-track">
                  <div style={{ width: `${recognition?.confidence || 0}%` }} />
                </div>

                <div className="prediction-list">
                  <h4>OTHER PREDICTIONS</h4>
                  {recognition?.other_predictions?.slice(0, 3).map((item, index) => (
                    <div className="prediction-row" key={`${item.food_name}-${index}`}>
                      <span>{item.food_name}</span>
                      <strong>{item.confidence}%</strong>
                    </div>
                  ))}
                </div>

                <div className="result-summary">
                  <CheckCircle2 size={17} />
                  Analysis completed successfully
                </div>
              </div>
            ) : (
              <div className="empty-insights">
                <div className="empty-illustration"><ScanSearch size={43} /></div>
                <h4>Waiting for your first scan</h4>
                <p>Upload a food image and let NUTRISCAN AI reveal what's on your plate.</p>
                <div className="empty-steps">
                  <span><b>01</b> Upload image</span>
                  <span><b>02</b> AI recognition</span>
                  <span><b>03</b> Nutrition insights</span>
                </div>
              </div>
            )}
          </div>
        </section>

        {result && (
          <>
            <section className="panel nutrition-panel" id="nutrition">
              <div className="panel-heading">
                <div>
                  <div className="section-kicker">NUTRITION BREAKDOWN</div>
                  <h3>Nutrition Overview</h3>
                  <p>Estimated values for {result.portion_grams} grams.</p>
                </div>
                <div className="heading-icon"><HeartPulse size={22} /></div>
              </div>

              {nutrition ? (
                <div className="nutrition-grid">
                  <div className="nutrition-card calories">
                    <div className="nutrition-icon"><Flame size={21} /></div>
                    <span>ENERGY</span>
                    <h2>{nutrition.calories_kcal}</h2>
                    <small>kcal</small>
                  </div>
                  <div className="nutrition-card">
                    <div className="nutrition-icon"><Activity size={21} /></div>
                    <span>PROTEIN</span>
                    <h2>{nutrition.protein_g}<small>g</small></h2>
                  </div>
                  <div className="nutrition-card">
                    <div className="nutrition-icon"><Utensils size={21} /></div>
                    <span>CARBS</span>
                    <h2>{nutrition.carbohydrates_g}<small>g</small></h2>
                  </div>
                  <div className="nutrition-card">
                    <div className="nutrition-icon"><Leaf size={21} /></div>
                    <span>FAT</span>
                    <h2>{nutrition.fat_g}<small>g</small></h2>
                  </div>
                  <div className="nutrition-card">
                    <div className="nutrition-icon"><Apple size={21} /></div>
                    <span>FIBRE</span>
                    <h2>{nutrition.fiber_g}<small>g</small></h2>
                  </div>
                </div>
              ) : (
                <div className="notice-message">Nutrition information is not available for this recognized food yet.</div>
              )}
              <p className="data-disclaimer">Approximate reference estimates only. Actual nutrition depends on ingredients and preparation.</p>
            </section>

            <section className="panel ingredient-panel" id="ingredients">
              <div className="panel-heading">
                <div>
                  <div className="section-kicker">FOOD COMPOSITION</div>
                  <h3>Ingredient Intelligence</h3>
                  <p>Recipe-based ingredient suggestions for your recognized food.</p>
                </div>
                <div className="heading-icon"><ChefHat size={22} /></div>
              </div>

              {ingredients ? (
                <>
                  <div className="ingredient-category"><Leaf size={17} /> {ingredients.category}</div>
                  <div className="ingredient-list">
                    {ingredients.ingredients.map((item) => (
                      <span key={item}><CheckCircle2 size={15} /> {item}</span>
                    ))}
                  </div>
                  <div className="allergen-box">
                    <ShieldAlert size={21} />
                    <div>
                      <strong>Possible allergens</strong>
                      <p>{ingredients.possible_allergens?.length
                        ? ingredients.possible_allergens.join(", ")
                        : "No allergens listed in the reference recipe. This does not mean the food is allergy-safe."}
                      </p>
                    </div>
                  </div>
                  <p className="data-disclaimer">{ingredients.verification_status}. Verify the complete recipe, packaging and cross-contact information before making allergy decisions.</p>
                </>
              ) : (
                <div className="notice-message">Ingredient suggestions are not available for this food yet.</div>
              )}
            </section>
          </>
        )}

        <footer className="app-footer">
          <div><Leaf size={16} /> NUTRISCAN AI <span>·</span> INTELLIGENT FOOD ANALYSIS</div>
          <p>AI-generated estimates are informational, not medical advice.</p>
        </footer>
      </main>
    </div>
  );
}

export default App;
