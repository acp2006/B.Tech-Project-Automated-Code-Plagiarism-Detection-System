const API_BASE = "http://localhost:8005/api/v1";

export interface User {
  id: string;
  email: string;
  official_email?: string;
  first_name?: string;
  last_name?: string;
  full_name?: string;
  mobile_number?: string;
  department?: string;
  designation?: string;
  role: "FACULTY" | "STUDENT" | "ADMIN" | "HOD" | "EVALUATOR" | string;
  status?: string;
  email_verified?: boolean;
  first_login?: boolean;
  created_at: string;
  updated_at?: string;
  last_login?: string;
}

export interface Submission {
  id: string;
  user_id: string;
  filename: string;
  language: string;
  status: "PENDING" | "COMPLETED" | "FAILED";
  created_at: string;
}

export interface SimilarityResult {
  id: string;
  submission_a_id: string;
  submission_b_id: string;
  tokens_similarity: number;
  ast_similarity: number;
  total_similarity: number;
  match_locations: Array<{ start_line: number; end_line: number }>;
}

export interface Defect {
  id: string;
  rule_id: string;
  category: "SMELL" | "SECURITY" | "BUG";
  severity: "LOW" | "MEDIUM" | "HIGH";
  line_number: number;
  description: string;
  code_snippet: string;
}

export interface AIExplanation {
  id: string;
  submission_id: string;
  summary: string;
  ai_generation_likelihood?: string;
  ai_generation_reason?: string;
  design_smells: Array<{ smell: string; reason: string }>;
  refactoring_tips: Array<{ tip: string; action: string }>;
  generated_at: string;
}


export interface AnalysisResult {
  submission: Submission;
  defects: Defect[];
  similarity: SimilarityResult[];
  ai_explanation?: AIExplanation;
  ast_json?: any;
}


export const api = {
  setToken: (token: string) => {
    localStorage.setItem("token", token);
  },

  getToken: () => {
    return localStorage.getItem("token");
  },

  logout: () => {
    localStorage.removeItem("token");
  },

  async request(endpoint: string, options: RequestInit = {}) {
    const token = this.getToken();
    const headers = new Headers(options.headers || {});

    if (token) {
      headers.set("Authorization", `Bearer ${token}`);
    }

    // Default to JSON body if payload exists and no multipart is set
    if (options.body && !(options.body instanceof FormData) && !headers.has("Content-Type")) {
      headers.set("Content-Type", "application/json");
    }

    const response = await fetch(`${API_BASE}${endpoint}`, {
      ...options,
      headers,
    });

    if (!response.ok) {
      let errorMsg = "API Request failed";
      try {
        const errorData = await response.json();
        if (typeof errorData.detail === "string") {
          errorMsg = errorData.detail;
        } else if (Array.isArray(errorData.detail)) {
          errorMsg = errorData.detail.map((err: any) => (typeof err === "string" ? err : err.msg || JSON.stringify(err))).join(", ");
        } else if (errorData.detail) {
          errorMsg = JSON.stringify(errorData.detail);
        }

      } catch (e) {
        // Failed to parse JSON error
      }
      throw new Error(errorMsg);
    }

    // Handle file downloads
    const contentType = response.headers.get("content-type");
    if (contentType && (contentType.includes("application/pdf") || contentType.includes("spreadsheetml"))) {
      return response.blob();
    }

    return response.json();
  },

  auth: {
    async register(data: any): Promise<User> {
      return api.request("/auth/register", {
        method: "POST",
        body: JSON.stringify(data),
      });
    },

    async login(emailOrForm: string | FormData, password?: string): Promise<User> {
      let body: URLSearchParams | FormData;
      if (emailOrForm instanceof FormData) {
        body = emailOrForm;
      } else {
        body = new URLSearchParams();
        body.append("username", (emailOrForm || "").trim().toLowerCase());
        body.append("password", (password || "").trim());
      }

      const res = await api.request("/auth/login", {
        method: "POST",
        headers: {
          "Content-Type": "application/x-www-form-urlencoded"
        },
        body: body.toString(),
      });

      if (res.access_token) {
        api.setToken(res.access_token);
      }
      return await api.auth.me();
    },


    async me(): Promise<User> {
      return api.request("/auth/me");
    },

    async activateSendOtp(officialEmail: string): Promise<any> {
      return api.request("/auth/activate/send-otp", {
        method: "POST",
        body: JSON.stringify({ official_email: officialEmail }),
      });
    },

    async activateVerifyOtp(officialEmail: string, otp: string): Promise<any> {
      return api.request("/auth/activate/verify-otp", {
        method: "POST",
        body: JSON.stringify({ official_email: officialEmail, otp }),
      });
    },

    async activateSetPassword(officialEmail: string, otp: string, newPassword: string): Promise<User> {
      const res = await api.request("/auth/activate/set-password", {
        method: "POST",
        body: JSON.stringify({ official_email: officialEmail, otp, new_password: newPassword }),
      });
      if (res.access_token) {
        api.setToken(res.access_token);
      }
      return await api.auth.me();
    },

    async adminCreateAccount(data: {
      official_email: string;
      full_name: string;
      password?: string;
      mobile_number?: string;
      department?: string;
      designation?: string;
      role?: string;
    }): Promise<User> {
      return api.request("/auth/admin/create-account", {
        method: "POST",
        body: JSON.stringify(data),
      });
    },

    async listEmployees(): Promise<User[]> {
      return api.request("/auth/admin/employees");
    },

    async resetEmployeePassword(userId: string, newPassword: string): Promise<User> {
      return api.request("/auth/admin/employees/reset-password", {
        method: "PUT",
        body: JSON.stringify({ user_id: userId, new_password: newPassword }),
      });
    },

    async updateEmployeeStatus(userId: string, status: string): Promise<User> {
      return api.request("/auth/admin/employees/status", {
        method: "PUT",
        body: JSON.stringify({ user_id: userId, status }),
      });
    },

    async deleteEmployee(userId: string): Promise<any> {
      return api.request(`/auth/users/${userId}`, {
        method: "DELETE",
      });
    },
  },

  submissions: {
    async list(): Promise<Submission[]> {
      return api.request("/submissions/");
    },

    async upload(file: File): Promise<Submission[]> {
      const formData = new FormData();
      formData.append("file", file);
      return api.request("/submissions/upload", {
        method: "POST",
        body: formData,
      });
    },

    async get(id: string): Promise<Submission> {
      return api.request(`/submissions/${id}`);
    },

    async delete(id: string): Promise<any> {
      return api.request(`/submissions/${id}`, {
        method: "DELETE",
      });
    },

    async clearAll(): Promise<{ message: string; cleared_count: number }> {
      return api.request("/submissions/clear/all", { method: "DELETE" });
    },

    async getContent(id: string): Promise<{ id: string; filename: string; content: string }> {
      return api.request(`/submissions/${id}/content`);
    },
  },


  analysis: {
    async run(id: string): Promise<AnalysisResult> {
      return api.request(`/analysis/run/${id}`, {
        method: "POST",
      });
    },

    async getResult(id: string): Promise<AnalysisResult> {
      return api.request(`/analysis/result/${id}`);
    },
  },

  reports: {
    async downloadPdf(submissionId: string): Promise<Blob> {
      return api.request(`/reports/pdf/${submissionId}`) as unknown as Blob;
    },

    async downloadExcelBatch(): Promise<Blob> {
      return api.request("/reports/excel/batch") as unknown as Blob;
    },

    async downloadCsvBatch(): Promise<Blob> {
      return api.request("/reports/csv/batch") as unknown as Blob;
    },
  },


  analytics: {
    async getDashboard(): Promise<any> {
      return api.request("/analytics/dashboard");
    },

    async askAIChat(question: string): Promise<any> {
      return api.request("/analytics/ai/chat", {
        method: "POST",
        body: JSON.stringify({ question }),
      });
    },
  },

  dashboard: {
    async getSummary(): Promise<{
      submissions_analyzed: number;
      files_analyzed: number;
      high_risk_matches: number;
      critical_matches: number;
    }> {
      return api.request("/dashboard/summary");
    },

    async getSimilarityDistribution(): Promise<Array<{
      range: string;
      count: number;
      label: string;
      severity: string;
    }>> {
      return api.request("/dashboard/similarity-distribution");
    },

    async getAttentionRequired(): Promise<Array<{
      id: string;
      assignment_title: string;
      highest_similarity: number;
      risk_level: string;
      evidence_count: number;
      status: string;
      submission_a_id: string;
      submission_b_id: string;
    }>> {
      return api.request("/dashboard/attention-required");
    },

    async getRecentAssignments(): Promise<Array<{
      id: string;
      title: string;
      course_code: string;
      subject: string;
      submission_count: number;
      status: string;
      created_at: string;
      completion_percent: number;
    }>> {
      return api.request("/dashboard/recent-assignments");
    },
  },

  hise: {
    async getMatrix(): Promise<{
      submissions: Array<{ id: string; filename: string; language: string }>;
      pairs: Array<{
        id: string;
        submission_a_id: string;
        submission_a: string;
        submission_b_id: string;
        submission_b: string;
        score_pct: number;
        risk_level: string;
        confidence: string;
      }>;
    }> {
      return api.request("/hise/matrix");
    },

    async getHighRiskCases(): Promise<{
      high_risk_count: number;
      cases: Array<{
        id: string;
        submission_a_id: string;
        submission_a: string;
        submission_b_id: string;
        submission_b: string;
        score_pct: number;
        risk_level: string;
        confidence: string;
      }>;
    }> {
      return api.request("/hise/risk/high");
    },

    async saveReview(pair_id: string, status: string, notes: string): Promise<any> {
      return api.request("/hise/review", {
        method: "POST",
        body: JSON.stringify({ pair_id, status, notes }),
      });
    },

    async getInvestigationDetail(submission_a_id: string, submission_b_id: string): Promise<any> {
      return api.request(`/hise/investigation/${submission_a_id}/${submission_b_id}`);
    },
  },

  assignments: {
    async list(): Promise<any[]> {
      return api.request("/assignments");
    },

    async create(data: any): Promise<any> {
      return api.request("/assignments", {
        method: "POST",
        body: JSON.stringify(data),
      });
    },

    async deleteSoft(id: string): Promise<any> {
      return api.request(`/assignments/${id}`, {
        method: "DELETE",
      });
    },

    async getAdminVault(): Promise<{ total_deleted_count: number; deleted_assignments: any[] }> {
      return api.request("/assignments/admin/vault");
    },

    async restore(id: string): Promise<any> {
      return api.request(`/assignments/admin/restore/${id}`, {
        method: "POST",
      });
    },
  },

  comms: {
    async getMessages(): Promise<any[]> {
      return api.request("/comms/messages");
    },

    async sendMessage(data: { recipient_id?: string; recipient_name?: string; content: string; category?: string }): Promise<any> {
      return api.request("/comms/send", {
        method: "POST",
        body: JSON.stringify(data),
      });
    },

    async getActivityFeed(): Promise<{ total_events_count: number; events: any[] }> {
      return api.request("/comms/activity-feed");
    },
  },
};




