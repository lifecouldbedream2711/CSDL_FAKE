// src/api/profileApi.js
import axiosClient from "./axiosClient";

const profileApi = {
  // Lấy thông tin user hiện tại
  getMe: async () => {
    const res = await axiosClient.get("/profile/me");
    // Chuẩn hóa dữ liệu trả về
    const u = res?.data?.profile ?? res?.data?.user ?? res?.data ?? {};
    return {
      user_id: u.user_id,
      email: u.email || "",
      full_name: u.full_name || "",
      phone: u.phone || "",
      role: u.role || "seeker",
      is_active: u.is_active ?? 1,
      created_at: u.created_at || null,
    };
  },

  // Cập nhật thông tin user
  update: async (data) => {
    const res = await axiosClient.put("/profile/me", data);
    const u = res?.data?.profile ?? res?.data?.user ?? res?.data ?? {};
    return {
      user_id: u.user_id,
      email: u.email || "",
      full_name: u.full_name || "",
      phone: u.phone || "",
      role: u.role || "seeker",
      is_active: u.is_active ?? 1,
      created_at: u.created_at || null,
    };
  },

  // Lấy danh sách kỹ năng của user
  listMine: async () => {
    const res = await axiosClient.get("/profile/skills");
    const list = Array.isArray(res?.data)
      ? res.data
      : Array.isArray(res?.data?.result)
      ? res.data.result
      : Array.isArray(res?.data?.profile_skills)
      ? res.data.profile_skills
      : [];

    return list.map((s) => ({
      skill_id: s.skill_id ?? s.id,
      name: s.name,
      level: s.level ?? 1,
      years_exp: s.years_exp ?? s.yearsExperience ?? 0,
    }));
  },

  upsertMine: (skillId, data) =>
    axiosClient.post(`/profile/skills/${skillId}`, data),

  removeMine: (skillId) =>
    axiosClient.delete(`/profile/skills/${skillId}`),

  getCV: () => axiosClient.get("/profile/cv"),
};

export default profileApi;