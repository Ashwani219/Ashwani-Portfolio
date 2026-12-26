import { Mail, Phone, MapPin, Terminal } from "lucide-react";
import { LinkedinIcon } from "@/components/ui/Icons";
import { profileData } from "@/data/profileData";

export function ContactSection() {
  return (
    <section id="contact" className="py-16 px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto space-y-10">
      <div className="pb-4 border-b border-[#1a2336]">
        <div className="flex items-center space-x-2 text-xs font-mono text-cyan-400 mb-2">
          <span className="h-2 w-2 rounded-full bg-cyan-400"></span>
          <span className="uppercase tracking-widest font-bold">COMMUNICATION CHANNEL</span>
        </div>
        <h2 className="text-2xl sm:text-3xl font-extrabold text-white tracking-tight">
          Let&apos;s Connect
        </h2>
        <p className="text-sm text-slate-400 mt-1 max-w-2xl">
          Open to entry-level roles in trade operations, market risk, and derivatives trading support.
        </p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
        {/* Left Info Card */}
        <div className="lg:col-span-5 fin-card p-6 sm:p-8 rounded-xl border border-[#1e293b] space-y-6">
          <div className="flex items-center space-x-2 text-xs font-mono text-cyan-400">
            <Terminal className="w-4 h-4" />
            <span>DIRECT CONTACT DETAILS</span>
          </div>

          <div className="space-y-4 text-xs font-mono">
            <div className="flex items-start space-x-3 text-slate-300">
              <Mail className="w-4 h-4 text-cyan-400 mt-0.5" />
              <div>
                <div className="text-[10px] text-slate-400 uppercase">Primary Email</div>
                <a href={`mailto:${profileData.email}`} className="text-sm font-semibold hover:text-cyan-300">
                  {profileData.email}
                </a>
              </div>
            </div>

            <div className="flex items-start space-x-3 text-slate-300">
              <Phone className="w-4 h-4 text-emerald-400 mt-0.5" />
              <div>
                <div className="text-[10px] text-slate-400 uppercase">Telephone / WhatsApp</div>
                <span className="text-sm font-semibold">{profileData.phone}</span>
              </div>
            </div>

            <div className="flex items-start space-x-3 text-slate-300">
              <MapPin className="w-4 h-4 text-amber-400 mt-0.5" />
              <div>
                <div className="text-[10px] text-slate-400 uppercase">Location</div>
                <span className="text-sm font-semibold">{profileData.location}</span>
              </div>
            </div>

            <div className="flex items-start space-x-3 text-slate-300">
              <LinkedinIcon className="w-4 h-4 text-blue-400 mt-0.5" />
              <div>
                <div className="text-[10px] text-slate-400 uppercase">LinkedIn Profile</div>
                <a
                  href={profileData.linkedin}
                  target="_blank"
                  rel="noreferrer"
                  className="text-sm font-semibold hover:text-cyan-300"
                >
                  linkedin.com/in/ashwani-kumar-singh-580301240
                </a>
              </div>
            </div>
          </div>

          <div className="p-4 rounded-lg bg-[#07090e] border border-[#1a2336] text-[11px] font-mono text-slate-400">
            Available for in-person and remote interviews across Mumbai, Bengaluru, Gurugram, Jaipur, and nationwide.
          </div>
        </div>

        <div className="lg:col-span-7 fin-card p-6 sm:p-8 rounded-xl border border-[#1e293b] flex flex-col items-start justify-center gap-4">
          <div className="rounded-lg bg-cyan-500/10 p-3 text-cyan-300">
            <Mail className="h-5 w-5" aria-hidden="true" />
          </div>
          <h3 className="text-xl font-bold text-white">Start a conversation</h3>
          <p className="max-w-md text-sm leading-relaxed text-slate-300">
            For roles, research questions, or collaboration, send me an email. The link opens a draft in your email app. You’ll need to send it there.
          </p>
          <a
            href={`mailto:${profileData.email}?subject=Portfolio%20inquiry`}
            className="rounded-lg bg-cyan-400 px-5 py-3 text-sm font-bold text-slate-950 hover:bg-cyan-300 focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-cyan-400"
          >
            Open email draft
          </a>
          <p className="max-w-md text-sm leading-relaxed text-slate-400">
            If no email app opens, copy the address from Contact Details or use LinkedIn.
          </p>
        </div>
      </div>
    </section>
  );
}
