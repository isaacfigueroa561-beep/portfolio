import { Link } from "wouter";

function LegalLayout({ title, updated, children }: { title: string; updated: string; children: React.ReactNode }) {
  return (
    <div className="min-h-[100dvh] w-full bg-background text-foreground font-sans">
      <header className="w-full px-8 md:px-16 py-8 border-b border-[#1a1a1a]">
        <Link href="/" className="font-serif font-bold text-xl text-[#F5F0E8] no-underline">
          IF.
        </Link>
      </header>

      <main className="px-8 md:px-16 py-16 md:py-24 max-w-3xl mx-auto">
        <h1 className="font-serif font-bold text-4xl md:text-6xl text-[#F5F0E8] uppercase leading-none mb-4">
          {title}
        </h1>
        <p className="font-sans font-light text-xs text-muted-foreground uppercase tracking-widest mb-16">
          Last updated {updated}
        </p>

        <div className="flex flex-col gap-10 font-sans font-light text-sm text-[#F5F0E8]/80 leading-relaxed [&_h2]:font-serif [&_h2]:font-semibold [&_h2]:text-lg [&_h2]:text-[#F5F0E8] [&_h2]:uppercase [&_h2]:tracking-wide [&_h2]:mb-3 [&_p]:mb-0 [&_ul]:list-disc [&_ul]:pl-5 [&_ul]:flex [&_ul]:flex-col [&_ul]:gap-1 [&_a]:text-[#FF4D00] [&_a]:underline [&_a]:underline-offset-2 [&_a]:hover:text-[#F5F0E8]">
          {children}
        </div>

        <div className="mt-20 pt-10 border-t border-[#1a1a1a] flex gap-8 font-sans font-light text-xs text-muted-foreground uppercase tracking-wide">
          <Link href="/privacy" className="hover:text-[#F5F0E8] transition-colors no-underline">Privacy Policy</Link>
          <Link href="/terms" className="hover:text-[#F5F0E8] transition-colors no-underline">Terms &amp; Conditions</Link>
          <Link href="/" className="hover:text-[#F5F0E8] transition-colors no-underline">Back Home</Link>
        </div>
      </main>
    </div>
  );
}

export function PrivacyPolicy() {
  return (
    <LegalLayout title="Privacy Policy" updated="December 7, 2026">
      <section>
        <h2>Overview</h2>
        <p>
          This site (isaacfigueroa.com) is operated by Isaac Figueroa to show my work and sell design,
          website, and systems services. This
          policy explains what information is collected when you use the site and how it's used. By
          using this site, you agree to the collection and use of information as described here.
        </p>
      </section>

      <section>
        <h2>Information You Provide</h2>
        <p>
          If you submit the contact form, start a project, book a call, or buy a package, I collect
          the information you enter: name, email, phone number, business or organization, project
          details, and any message content. This information is used to respond to you, deliver the
          work you buy, and keep basic business records. It is not sold or shared with
          third parties, other than the service providers below that process it on my behalf.
        </p>
      </section>

      <section>
        <h2>Automatically Collected Information</h2>
        <p>
          Like most websites, basic technical information (browser type, device type, pages visited,
          referring site, and approximate location derived from IP address) may be collected
          automatically through analytics and advertising tools, including Google Analytics/Ads and
          Meta Pixel, to understand how visitors use the site and to measure ad performance.
        </p>
      </section>

      <section>
        <h2>Cookies</h2>
        <p>
          This site may use cookies and similar technologies (such as the Meta Pixel) to remember
          preferences and measure traffic. You can disable cookies through your browser settings; the
          site will still function, though some analytics features may not.
        </p>
      </section>

      <section>
        <h2>Third Party Services</h2>
        <p>Data submitted or collected may pass through the following third party services:</p>
        <ul>
          <li>Stripe: processes payments. Card details go directly to Stripe and are never seen or stored by me.</li>
          <li>Web3Forms: emails me your form and project details</li>
          <li>Trello: where I organize your project internally</li>
          <li>Google Calendar: processes call bookings</li>
          <li>Vercel: hosts this site</li>
          <li>Google Analytics / Tag Manager / Meta Pixel: site and ad performance analytics</li>
        </ul>
        <p>Each of these services has its own privacy policy governing how it handles your data.</p>
      </section>

      <section>
        <h2>Data Retention</h2>
        <p>
          Inquiries and booking requests are kept only as long as needed to respond to you. Order and
          payment records are kept as long as required for tax and accounting purposes.
        </p>
      </section>

      <section>
        <h2>Your Rights</h2>
        <p>
          You may request access to, correction of, or deletion of any personal information you've
          submitted by emailing{" "}
          <a href="mailto:isaacfigueroa561@gmail.com">isaacfigueroa561@gmail.com</a>.
        </p>
      </section>

      <section>
        <h2>Changes to This Policy</h2>
        <p>
          This policy may be updated from time to time. Changes will be posted on this page with a
          revised "last updated" date.
        </p>
      </section>

      <section>
        <h2>Contact</h2>
        <p>
          Questions about this policy? Reach out at{" "}
          <a href="mailto:isaacfigueroa561@gmail.com">isaacfigueroa561@gmail.com</a>.
        </p>
      </section>
    </LegalLayout>
  );
}

export function TermsAndConditions() {
  return (
    <LegalLayout title="Terms &amp; Conditions" updated="December 7, 2026">
      <section>
        <h2>Agreement</h2>
        <p>
          These terms govern your use of isaacfigueroa.com and any package or project you buy here
          from Isaac Figueroa ("I," "me"). By browsing the site, submitting a form, or paying for a
          package, you agree to these terms.
        </p>
      </section>

      <section>
        <h2>Site Content</h2>
        <p>
          All project work, case studies, images, and written content on this site are shown for
          portfolio purposes. Some projects are shown under agreement with past clients; case study
          details are shared to demonstrate process and results, not to disclose confidential client
          information.
        </p>
      </section>

      <section>
        <h2>Intellectual Property</h2>
        <p>
          Unless otherwise noted, all designs, branding, and written content on this site are my own
          work and may not be reproduced, redistributed, or used commercially without written
          permission. Client logos, brands, and marks shown belong to their respective owners.
        </p>
      </section>

      <section>
        <h2>Inquiries &amp; Calls</h2>
        <p>
          Submitting the contact form or booking a call does not create a contract. Websites and
          custom systems are quoted after a call; that work begins once you accept a written scope,
          timeline, and price and pay the deposit stated in it.
        </p>
      </section>

      <section>
        <h2>Creative Packages &amp; Payment</h2>
        <p>
          Creative packages (Essentials, Campaign, and Signature Brand) are sold at the prices shown
          on this site, in US dollars, through Stripe. Essentials and Campaign are paid in full at
          checkout. Signature Brand starts with a 50% deposit; the remaining balance is due before
          final files are delivered. Paying creates an agreement for the work described in the
          package you chose.
        </p>
      </section>

      <section>
        <h2>Timelines</h2>
        <p>
          Turnaround times are in business days and start once I have your project details and any
          files I need. If I&rsquo;m waiting on information or feedback from you, the timeline pauses
          until I receive it.
        </p>
      </section>

      <section>
        <h2>Revisions &amp; the Free Redo</h2>
        <p>
          Each package includes the number of revision rounds listed. If the first draft misses the
          direction you described, I&rsquo;ll redo it once at no charge. Changes beyond the included
          rounds, or new requests outside the package, are quoted separately before I do them.
        </p>
      </section>

      <section>
        <h2>Cancellations &amp; Refunds</h2>
        <p>
          If you cancel before I start work, you&rsquo;ll get a full refund. Once work has started,
          payments are non-refundable, and the free redo above is how I make things right. If I
          can&rsquo;t deliver the work, you&rsquo;ll get a refund for whatever wasn&rsquo;t delivered.
        </p>
      </section>

      <section>
        <h2>Ownership of Your Files</h2>
        <p>
          Once your package is paid in full, you own the final files I deliver and can use them
          however you like. Fonts, stock photos, and other licensed assets remain under their own
          licenses. I may show the finished work in my portfolio unless you ask me not to.
        </p>
      </section>

      <section>
        <h2>No Warranty</h2>
        <p>
          This site and its content are provided "as is," without warranties of any kind. I make
          reasonable efforts to keep information accurate and the site available, but don't guarantee
          uninterrupted access or that all content is fully up to date.
        </p>
      </section>

      <section>
        <h2>Limitation of Liability</h2>
        <p>
          I'm not liable for any indirect, incidental, or consequential damages arising from your use
          of this site, to the fullest extent permitted by law.
        </p>
      </section>

      <section>
        <h2>External Links</h2>
        <p>
          This site links to third party sites (live client projects, social profiles, scheduling
          tools). I'm not responsible for the content or practices of those external sites.
        </p>
      </section>

      <section>
        <h2>Changes to These Terms</h2>
        <p>
          These terms may be updated periodically. Continued use of the site after changes are posted
          means you accept the revised terms.
        </p>
      </section>

      <section>
        <h2>Contact</h2>
        <p>
          Questions about these terms? Reach out at{" "}
          <a href="mailto:isaacfigueroa561@gmail.com">isaacfigueroa561@gmail.com</a>.
        </p>
      </section>
    </LegalLayout>
  );
}
