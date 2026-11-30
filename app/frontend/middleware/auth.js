import { userStore } from "~/stores/user";
import { windowStore } from "~/stores/window";
export default defineNuxtRouteMiddleware(async(to) => {
  windowStore().loading = true
  if (! await userStore().initToken()) {
    return navigateTo('/admin/login')
  }
})
